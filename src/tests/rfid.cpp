// Test 2: print the UID of the card on the reader.
// Expected: firmware version 0x88, 0x91, 0x92 or 0xB2, then one line per card.
// 0x00 or 0xFF means: check the wiring (SPI pins, 3V3, GND).

#include <Arduino.h>
#include <MFRC522.h>
#include <SPI.h>

#include "pins.h"

namespace {

MFRC522 rfid(PIN_RFID_SS, PIN_RFID_RST);

String uidToString(const MFRC522::Uid &uid) {
  String s;
  for (byte i = 0; i < uid.size; i++) {
    if (uid.uidByte[i] < 0x10) s += '0';
    s += String(uid.uidByte[i], HEX);
  }
  s.toUpperCase();
  return s;
}

}  // namespace

void setup() {
  Serial.begin(115200);
  delay(500);
  Serial.println("\n[test_rfid] Start");

  SPI.begin(PIN_RFID_SCK, PIN_RFID_MISO, PIN_RFID_MOSI, PIN_RFID_SS);
  rfid.PCD_Init();
  delay(10);

  const byte version = rfid.PCD_ReadRegister(MFRC522::VersionReg);
  Serial.printf("[test_rfid] RC522 version: 0x%02X\n", version);
  if (version == 0x00 || version == 0xFF) {
    Serial.println("[test_rfid] No response from the RC522, check the wiring");
  }
  Serial.println("[test_rfid] Place a card ...");
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) {
    delay(50);
    return;
  }
  const auto type = rfid.PICC_GetType(rfid.uid.sak);
  Serial.printf("UID %s  (%s)\n", uidToString(rfid.uid).c_str(),
                String(rfid.PICC_GetTypeName(type)).c_str());
  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
}
