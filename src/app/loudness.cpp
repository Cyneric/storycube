// Makes speech louder without clipping the amp: mono mix, fixed boost, limiter.
//
// ESP32-audioI2S calls audio_process_i2s() after volume and equalizer, right
// before the samples go to the amp. Audio.h is left out on purpose: it declares
// the function as weak, which would make this definition weak as well.

#include <Arduino.h>

#include <algorithm>
#include <cmath>

namespace {

constexpr float kFullScale = 2147483648.0f;

constexpr float kBoost = 2.0f;  // +6 dB

// With GAIN at 9 dB, full scale is about 5 V peak. The battery supplies 3.6 to
// 4.2 V, so anything above roughly -3 dB would clip in the amp.
constexpr float kCeiling = 0.708f * kFullScale;

// The limiter delays the sound by one block (1.5 ms), so it can turn down
// smoothly before a peak arrives. It recovers with a 200 ms time constant.
constexpr int kBlock = 64;
constexpr float kRelease = 0.0072f;  // per block at 44.1 kHz

float delayed[kBlock] = {};
int pos = 0;
float peak = 0.0f;         // of the block being filled
float neededBefore = 1.0f;  // gain the delayed block needs
float gain = 1.0f;
float step = 0.0f;

float neededGain(float p) { return p > kCeiling ? kCeiling / p : 1.0f; }

void nextBlock() {
  const float needed = neededGain(peak);
  const float recovered = gain + (1.0f - gain) * kRelease;
  const float target = std::min({neededBefore, needed, recovered});
  step = (target - gain) / kBlock;
  neededBefore = needed;
  peak = 0.0f;
  pos = 0;
}

}  // namespace

void audio_process_i2s(int32_t *samples, int16_t frames, bool *continueI2S) {
  for (int i = 0; i < frames; i++) {
    // The amp plays only the left channel while its SD pin is at 3.3 V, so mix
    // both channels, otherwise everything on the right would be missing.
    const float in =
        (static_cast<float>(samples[2 * i]) + static_cast<float>(samples[2 * i + 1])) * 0.5f * kBoost;

    const float out = std::clamp(delayed[pos] * gain, -kCeiling, kCeiling);
    samples[2 * i] = samples[2 * i + 1] = static_cast<int32_t>(out);

    delayed[pos] = in;
    peak = std::max(peak, std::fabs(in));
    gain += step;
    if (++pos == kBlock) nextBlock();
  }
  *continueI2S = true;
}
