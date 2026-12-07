#include "progress.h"

#include <Preferences.h>

namespace progress {
namespace {

Preferences prefs;

// NVS keys are limited to 15 characters. 4- and 7-byte UIDs (8 and 14 hex
// characters) fit; longer ones are shortened to their last 15 characters.
String keyFor(const String &uid) {
  return uid.length() <= 15 ? uid : uid.substring(uid.length() - 15);
}

}  // namespace

void begin() { prefs.begin("progress", false); }

Position load(const String &uid) {
  // Stored as "<seconds>|<path>".
  const String raw = prefs.getString(keyFor(uid).c_str(), "");
  const int sep = raw.indexOf('|');
  if (sep < 0) return {"", 0};
  return {raw.substring(sep + 1), static_cast<uint32_t>(raw.substring(0, sep).toInt())};
}

void save(const String &uid, const String &file, uint32_t seconds) {
  if (uid.isEmpty() || file.isEmpty()) return;
  const String value = String(seconds) + "|" + file;
  const String key = keyFor(uid);
  // Skip the flash write when nothing changed.
  if (prefs.getString(key.c_str(), "") == value) return;
  prefs.putString(key.c_str(), value);
}

void clear(const String &uid) { prefs.remove(keyFor(uid).c_str()); }

}  // namespace progress
