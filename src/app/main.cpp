// Storycube: placing a card plays the card's folder and picks up where it
// left off last time.
//
// Not in yet: USB drive mode, voice prompts, auto power off, low battery warning.

#include <Arduino.h>
#include <Audio.h>
#include <SD.h>
#include <SPI.h>

#include <algorithm>
#include <vector>

#include "cards.h"
#include "input.h"
#include "pins.h"
#include "progress.h"

namespace {

// 21 is the library maximum. From the battery the amp (GAIN 9 dB) clips at the
// top steps and the 5 cm speaker rattles, so the knob stops below that.
constexpr int kMaxVolume = 18;
constexpr int kStartVolume = 12;

// Equalizer in dB: low shelf at 500 Hz, peak at 1.8 kHz, high shelf at 6 kHz.
// The small speaker cannot play deep bass, it only makes the cone flap and
// distort; less bass and a little more midrange make voices fuller. The
// library lowers the overall level by the largest boost, so this cannot clip.
constexpr float kEqLow = -6.0f;
constexpr float kEqMid = 3.0f;
constexpr float kEqHigh = 0.0f;

constexpr uint32_t kSaveEveryMs = 30000;  // while playing; worst case after power off
constexpr uint32_t kFirstSaveMs = 2000;    // after a track starts; a flash write at the switch would cost time
constexpr uint32_t kDrainMs = 200;         // the I2S buffer still holds up to 186 ms after the last frame
constexpr uint32_t kRewindOnResume = 3;   // seconds of context when a card comes back

SPIClass sdSpi(HSPI);
Audio audio;

String cardUid;                 // card on the reader, empty = none
String loadedUid;               // card whose folder is loaded
std::vector<String> tracks;
size_t trackIndex = 0;
bool paused = false;
int volume = kStartVolume;
uint32_t lastSave = 0;

void amp(bool on) { digitalWrite(PIN_AMP_SD, on ? HIGH : LOW); }

String folderFor(const String &uid) { return "/cards/" + uid; }

bool isAudioFile(String name) {
  name.toLowerCase();
  return name.endsWith(".mp3") && !name.startsWith(".");  // skip the ._ files macOS leaves behind
}

// Reads the folder's MP3s in alphabetical order. Creates the folder if it is missing.
void loadFolder(const String &uid) {
  tracks.clear();
  trackIndex = 0;
  loadedUid = uid;

  const String folder = folderFor(uid);
  if (!SD.exists(folder)) {
    SD.mkdir("/cards");
    SD.mkdir(folder);
    Serial.printf("[box] New card, created folder %s. Copy MP3s into it on a PC.\n", folder.c_str());
    return;
  }

  File dir = SD.open(folder);
  for (File f = dir.openNextFile(); f; f = dir.openNextFile()) {
    if (!f.isDirectory() && isAudioFile(f.name())) tracks.push_back(f.path());
  }
  std::sort(tracks.begin(), tracks.end());

  Serial.printf("[box] %s: %u tracks\n", folder.c_str(), static_cast<unsigned>(tracks.size()));
  if (SD.exists(folder + "/name.txt")) {
    File n = SD.open(folder + "/name.txt");
    Serial.printf("[box] Name: %s\n", n.readStringUntil('\n').c_str());
  }
}

void saveProgress() {
  if (loadedUid.isEmpty() || trackIndex >= tracks.size()) return;
  progress::save(loadedUid, tracks[trackIndex], audio.getAudioCurrentTime());
  lastSave = millis();
}

void playTrack(size_t index, uint32_t startSeconds = 0) {
  if (index >= tracks.size()) {
    Serial.println("[box] End of list");
    audio.stopSong();
    delay(kDrainMs);
    amp(false);
    trackIndex = 0;
    paused = false;
    // Next time the card starts again from the first chapter.
    progress::clear(loadedUid);
    return;
  }
  trackIndex = index;
  paused = false;
  amp(true);
  Serial.printf("[box] Track %u/%u from %us: %s\n", static_cast<unsigned>(index + 1),
                static_cast<unsigned>(tracks.size()), static_cast<unsigned>(startSeconds),
                tracks[index].c_str());
  audio.connecttoFS(SD, tracks[index].c_str(), startSeconds > 0 ? startSeconds : -1);
  lastSave = millis() - kSaveEveryMs + kFirstSaveMs;  // loop() saves the new track shortly
}

// Starts the loaded folder where it stopped last time, or at the beginning.
void playFromSaved() {
  if (tracks.empty()) return;
  const progress::Position pos = progress::load(loadedUid);
  if (!pos.file.isEmpty()) {
    const auto it = std::find(tracks.begin(), tracks.end(), pos.file);
    if (it != tracks.end()) {
      const uint32_t start = pos.seconds > kRewindOnResume ? pos.seconds - kRewindOnResume : 0;
      playTrack(static_cast<size_t>(it - tracks.begin()), start);
      return;
    }
    Serial.printf("[box] Saved file missing: %s\n", pos.file.c_str());
  }
  playTrack(0);
}

void pause() {
  if (audio.isRunning()) {
    audio.pauseResume();
    paused = true;
    amp(false);
    saveProgress();
    Serial.println("[box] Paused");
  }
}

void resume() {
  if (paused) {
    amp(true);
    audio.pauseResume();
    paused = false;
    Serial.println("[box] Resumed");
  } else if (!audio.isRunning() && !tracks.empty()) {
    playTrack(trackIndex);
  }
}

void onCardChanged(const String &uid) {
  cardUid = uid;
  if (uid.isEmpty()) {
    Serial.println("[box] Card removed");
    pause();
    return;
  }
  Serial.printf("[box] Card %s\n", uid.c_str());
  if (uid == loadedUid && paused) {
    resume();  // the same card was put back
    return;
  }
  saveProgress();  // the previous card, if one was loaded
  audio.stopSong();
  paused = false;
  loadFolder(uid);
  playFromSaved();
}

void onInput(input::Event e) {
  using input::Event;
  if (e == Event::PlayPause || e == Event::Next || e == Event::Prev)
    Serial.printf("[box] Button %s\n", e == Event::PlayPause ? "knob" : e == Event::Next ? "next" : "back");
  switch (e) {
    case Event::VolumeUp:
    case Event::VolumeDown:
      volume = constrain(volume + (e == Event::VolumeUp ? 1 : -1), 0, kMaxVolume);
      audio.setVolume(volume);
      Serial.printf("[box] Volume %d\n", volume);
      break;
    case Event::PlayPause:
      if (cardUid.isEmpty()) break;
      if (audio.isRunning()) pause();
      else resume();
      break;
    case Event::Next:
      if (!cardUid.isEmpty() && !tracks.empty()) playTrack(trackIndex + 1);
      break;
    case Event::Prev:
      // Like a CD player: after 3 seconds jump back to the start, otherwise to the previous track.
      if (cardUid.isEmpty() || tracks.empty()) break;
      if (audio.getAudioCurrentTime() > 3 || trackIndex == 0) playTrack(trackIndex);
      else playTrack(trackIndex - 1);
      break;
    case Event::None:
      break;
  }
}

void onAudioInfo(Audio::msg_t m) {
  if (m.e == Audio::evt_eof) {
    playTrack(trackIndex + 1);
    return;
  }
  if (m.e == Audio::evt_info || m.e == Audio::evt_log) Serial.printf("[audio] %s\n", m.msg);
}

}  // namespace

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\n[box] Start");

  pinMode(PIN_AMP_SD, OUTPUT);
  amp(false);

  sdSpi.begin(PIN_SD_SCK, PIN_SD_MISO, PIN_SD_MOSI, PIN_SD_CS);
  if (!SD.begin(PIN_SD_CS, sdSpi, 20000000)) {
    Serial.println("[box] SD card not found");
    while (true) delay(1000);
  }

  Audio::audio_info_callback = onAudioInfo;
  audio.setPinout(PIN_I2S_BCLK, PIN_I2S_LRC, PIN_I2S_DIN);
  audio.setVolume(volume);
  audio.setTone(kEqLow, kEqMid, kEqHigh);

  progress::begin();
  cards::begin();
  input::begin();
  Serial.println("[box] Ready, place a card");
}

void loop() {
  audio.loop();

  String uid;
  if (cards::poll(uid)) onCardChanged(uid);

  const input::Event e = input::poll();
  if (e != input::Event::None) onInput(e);

  if (audio.isRunning() && millis() - lastSave >= kSaveEveryMs) saveProgress();

  vTaskDelay(1);
}
