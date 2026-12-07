#include "input.h"

#include "pins.h"

namespace input {
namespace {

// Quadrature decoding with a state table, which filters out contact bounce.
// The KY-040 goes through 4 state changes per detent.
constexpr int8_t kTransitions[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};

volatile uint8_t encState = 0;
volatile int16_t encCount = 0;

void IRAM_ATTR onEncoder() {
  encState = ((encState << 2) | (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B)) & 0x0F;
  encCount += kTransitions[encState];
}

struct Button {
  int pin;
  Event event;
  bool stable = true;  // HIGH = released
  bool lastRead = true;
  uint32_t changedAt = 0;
};

Button buttons[] = {
    {PIN_ENC_SW, Event::PlayPause},
    {PIN_BTN_NEXT, Event::Next},
    {PIN_BTN_PREV, Event::Prev},
};

constexpr uint32_t kDebounceMs = 30;

}  // namespace

void begin() {
  pinMode(PIN_ENC_A, INPUT_PULLUP);
  pinMode(PIN_ENC_B, INPUT_PULLUP);
  encState = (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B);
  attachInterrupt(PIN_ENC_A, onEncoder, CHANGE);
  attachInterrupt(PIN_ENC_B, onEncoder, CHANGE);

  for (auto &b : buttons) pinMode(b.pin, INPUT_PULLUP);
}

Event poll() {
  noInterrupts();
  const int16_t count = encCount;
  if (count >= 4 || count <= -4) encCount -= (count / 4) * 4;
  interrupts();
  // Swap the direction here if the encoder ends up mounted the other way round.
  if (count >= 4) return Event::VolumeUp;
  if (count <= -4) return Event::VolumeDown;

  const uint32_t now = millis();
  for (auto &b : buttons) {
    const bool r = digitalRead(b.pin);
    if (r != b.lastRead) {
      b.lastRead = r;
      b.changedAt = now;
    }
    if (r != b.stable && now - b.changedAt >= kDebounceMs) {
      b.stable = r;
      if (!r) return b.event;  // fire on press
    }
  }
  return Event::None;
}

}  // namespace input
