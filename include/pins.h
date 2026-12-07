#pragma once

// Pin assignment, see docs/hardware.md

// MAX98357A (I2S)
constexpr int PIN_I2S_BCLK = 4;
constexpr int PIN_I2S_LRC = 5;
constexpr int PIN_I2S_DIN = 6;
constexpr int PIN_AMP_SD = 7;  // HIGH = amplifier on, LOW = off

// microSD (own SPI bus, HSPI)
constexpr int PIN_SD_CS = 10;
constexpr int PIN_SD_MOSI = 11;
constexpr int PIN_SD_SCK = 12;
constexpr int PIN_SD_MISO = 13;

// RC522 (global SPI bus, FSPI)
constexpr int PIN_RFID_SCK = 15;
constexpr int PIN_RFID_MISO = 16;
constexpr int PIN_RFID_MOSI = 17;
constexpr int PIN_RFID_SS = 18;
constexpr int PIN_RFID_RST = 8;

// KY-040
constexpr int PIN_ENC_A = 39;   // CLK
constexpr int PIN_ENC_B = 40;   // DT
constexpr int PIN_ENC_SW = 41;  // press = play/pause

// Push buttons (to GND, internal pull-up)
constexpr int PIN_BTN_PREV = 2;
constexpr int PIN_BTN_NEXT = 42;

// Battery through a 2x100k voltage divider
constexpr int PIN_BATT_ADC = 1;

// Onboard RGB LED (48 or 38 depending on the board)
constexpr int PIN_LED = 48;
