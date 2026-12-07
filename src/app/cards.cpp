#include "cards.h"

#include <MFRC522.h>
#include <SPI.h>

#include "pins.h"

namespace cards {
namespace {

MFRC522 rfid(PIN_RFID_SS, PIN_RFID_RST);

constexpr uint32_t kPollMs = 150;
constexpr int kMissesUntilRemoved = 3;  // about half a second

String current;
int misses = 0;
uint32_t lastPoll = 0;

String uidToString(const MFRC522::Uid &uid) {
  String s;
  for (byte i = 0; i < uid.size; i++) {
    if (uid.uidByte[i] < 0x10) s += '0';
    s += String(uid.uidByte[i], HEX);
  }
  s.toUpperCase();
  return s;
}

// WakeupA also reaches cards in the HALT state, so it sees a card that has
// been sitting on the reader all along.
bool readCard(String &uid) {
  byte atqa[2];
  byte size = sizeof(atqa);
  if (rfid.PICC_WakeupA(atqa, &size) != MFRC522::STATUS_OK) return false;
  if (!rfid.PICC_ReadCardSerial()) return false;
  uid = uidToString(rfid.uid);
  rfid.PICC_HaltA();
  return true;
}

}  // namespace

void begin() {
  SPI.begin(PIN_RFID_SCK, PIN_RFID_MISO, PIN_RFID_MOSI, PIN_RFID_SS);
  rfid.PCD_Init();
  const byte version = rfid.PCD_ReadRegister(MFRC522::VersionReg);
  Serial.printf("[cards] RC522 version 0x%02X\n", version);
}

bool poll(String &uid) {
  const uint32_t now = millis();
  if (now - lastPoll < kPollMs) return false;
  lastPoll = now;

  String seen;
  if (readCard(seen)) {
    misses = 0;
    if (seen != current) {
      current = seen;
      uid = current;
      return true;
    }
    return false;
  }

  if (current.isEmpty()) return false;
  if (++misses < kMissesUntilRemoved) return false;
  current = "";
  uid = "";
  return true;
}

}  // namespace cards
