#pragma once

#include <Arduino.h>

// RC522: detects when a card is placed or removed.
namespace cards {

void begin();

// Call regularly. Returns true when something changed; uid then holds the
// UID of the card on the reader, or is empty.
bool poll(String &uid);

}  // namespace cards
