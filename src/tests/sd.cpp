// Test 3: read the SD card and play an MP3.
// Expected: a file listing of the SD card, then the first MP3 found plays.
// The SD card has to be formatted as FAT32.

#include <Arduino.h>
#include <Audio.h>
#include <SD.h>
#include <SPI.h>

#include "pins.h"

namespace {

SPIClass sdSpi(HSPI);
Audio audio;

String firstMp3;

void listDir(fs::FS &fs, const char *path, int depth) {
  File dir = fs.open(path);
  if (!dir || !dir.isDirectory()) return;
  File f = dir.openNextFile();
  while (f) {
    for (int i = 0; i < depth; i++) Serial.print("  ");
    if (f.isDirectory()) {
      Serial.printf("%s/\n", f.name());
      if (depth < 3) listDir(fs, f.path(), depth + 1);
    } else {
      Serial.printf("%s  (%u bytes)\n", f.name(), static_cast<unsigned>(f.size()));
      String p = f.path();
      if (firstMp3.isEmpty() && p.endsWith(".mp3")) firstMp3 = p;
    }
    f = dir.openNextFile();
  }
}

void onAudioInfo(Audio::msg_t m) { Serial.printf("[audio] %s: %s\n", m.s, m.msg); }

}  // namespace

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\n[test_sd] Start");

  pinMode(PIN_AMP_SD, OUTPUT);
  digitalWrite(PIN_AMP_SD, HIGH);

  sdSpi.begin(PIN_SD_SCK, PIN_SD_MISO, PIN_SD_MOSI, PIN_SD_CS);
  // Slow clock first: long jumper wires do not cope with 20 MHz.
  if (!SD.begin(PIN_SD_CS, sdSpi, 4000000)) {
    Serial.println("[test_sd] SD card not found");
    while (true) delay(1000);
  }
  Serial.printf("[test_sd] SD card: %llu MB\n", SD.cardSize() / (1024 * 1024));
  listDir(SD, "/", 0);

  if (firstMp3.isEmpty()) {
    Serial.println("[test_sd] No MP3 found");
    return;
  }

  Audio::audio_info_callback = onAudioInfo;
  audio.setPinout(PIN_I2S_BCLK, PIN_I2S_LRC, PIN_I2S_DIN);
  audio.setVolume(21);  // 0..21, full volume to judge the loudness
  Serial.printf("[test_sd] Playing %s\n", firstMp3.c_str());
  audio.connecttoFS(SD, firstMp3.c_str());
}

void loop() {
  audio.loop();
  vTaskDelay(1);
}
