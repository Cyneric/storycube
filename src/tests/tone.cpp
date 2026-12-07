// Test 1: sine tone through the MAX98357A.
// Expected: 440 Hz and 880 Hz in turn, one second each, quiet.
// Hum or hiss in the gaps points to a ground or supply problem.

#include <Arduino.h>
#include <ESP_I2S.h>

#include "pins.h"

namespace {

constexpr uint32_t kSampleRate = 44100;
constexpr int16_t kAmplitude = 3000;  // out of 32767, quiet on purpose

I2SClass i2s;

void playTone(float freq, uint32_t ms) {
  static int16_t buf[256];
  static float phase = 0;
  const float step = 2.0f * PI * freq / kSampleRate;
  uint32_t samplesLeft = kSampleRate * ms / 1000;
  while (samplesLeft > 0) {
    const size_t n = min<uint32_t>(samplesLeft, 256);
    for (size_t i = 0; i < n; i++) {
      buf[i] = static_cast<int16_t>(kAmplitude * sinf(phase));
      phase += step;
      if (phase > 2.0f * PI) phase -= 2.0f * PI;
    }
    i2s.write(reinterpret_cast<uint8_t *>(buf), n * sizeof(int16_t));
    samplesLeft -= n;
  }
}

void playSilence(uint32_t ms) {
  static int16_t buf[256] = {};
  uint32_t samplesLeft = kSampleRate * ms / 1000;
  while (samplesLeft > 0) {
    const size_t n = min<uint32_t>(samplesLeft, 256);
    i2s.write(reinterpret_cast<uint8_t *>(buf), n * sizeof(int16_t));
    samplesLeft -= n;
  }
}

}  // namespace

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\n[test_tone] Start");

  pinMode(PIN_AMP_SD, OUTPUT);
  digitalWrite(PIN_AMP_SD, HIGH);

  i2s.setPins(PIN_I2S_BCLK, PIN_I2S_LRC, PIN_I2S_DIN);
  if (!i2s.begin(I2S_MODE_STD, kSampleRate, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_MONO)) {
    Serial.println("[test_tone] I2S start failed");
    while (true) delay(1000);
  }
  Serial.println("[test_tone] I2S running");
}

void loop() {
  Serial.println("440 Hz");
  playTone(440, 1000);
  playSilence(300);
  Serial.println("880 Hz");
  playTone(880, 1000);
  playSilence(1000);
}
