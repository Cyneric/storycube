#pragma once

#include <Arduino.h>

// Remembers per card where playback stopped, in the ESP32's NVS flash.
// The file is stored by name, so adding or renaming other files in the card's
// folder does not shift the position to a different chapter.
namespace progress {

struct Position {
  String file;       // full path on the SD card, empty = nothing saved
  uint32_t seconds;  // position inside the file
};

void begin();
Position load(const String &uid);
void save(const String &uid, const String &file, uint32_t seconds);
void clear(const String &uid);

}  // namespace progress
