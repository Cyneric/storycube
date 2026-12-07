#pragma once

#include <Arduino.h>

// Rotary encoder (KY-040) and push buttons.
namespace input {

enum class Event { None, VolumeUp, VolumeDown, PlayPause, Next, Prev };

void begin();

// Returns at most one event per call.
Event poll();

}  // namespace input
