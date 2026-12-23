# SPDX-License-Identifier: GPL-3.0-only
"""PlatformIO pre-build script: patch ESP32-audioI2S 3.4.7 for gapless tracks.

1. The library restarts the I2S output at the first frame of every file. That
   throws away up to 186 ms of sound still waiting in the DMA buffer, so the
   end of each chapter is cut off. Restart only when the sample rate changes.
2. While it parses the ID3 tag, it reads up to 64 KB from the SD card per
   step. Read only what the parser needs, so the next file is ready before the
   DMA buffer runs empty.

The build stops if the library source no longer matches.
"""

from pathlib import Path

Import("env")  # noqa: F821

MARK = "// storycube patch"

PATCHES = [
    (
        "    m_i2s_items.sampleRate = sampRate;\n    reconfigI2S();\n",
        f"    if (sampRate == m_i2s_items.sampleRate) return true; {MARK}: keep the DMA buffer playing\n"
        "    m_i2s_items.sampleRate = sampRate;\n    reconfigI2S();\n",
    ),
    (
        "    m_prlf.availableBytes = min(InBuff.writeSpace(), (size_t)(m_audioFileSize - m_audioFilePosition));\n"
        "    m_prlf.bytesAddedToBuffer = audioFileRead(",
        "    m_prlf.availableBytes = min(InBuff.writeSpace(), (size_t)(m_audioFileSize - m_audioFilePosition));\n"
        f"    if (m_codec == CODEC_MP3 && !m_f_stream) {{ {MARK}: small reads until the header is parsed\n"
        "        const bool enough = InBuff.bufferFilled() > m_frameSizeMP3;\n"
        "        m_prlf.availableBytes = enough ? 0 : min(m_prlf.availableBytes, (uint32_t)20480);\n"
        "    }\n"
        "    if (m_prlf.availableBytes) m_prlf.bytesAddedToBuffer = audioFileRead(",
    ),
]

path = Path(env.subst("$PROJECT_LIBDEPS_DIR/$PIOENV")) / "ESP32-audioI2S/src/Audio.cpp"  # noqa: F821
source = path.read_bytes().decode("utf-8").replace("\r\n", "\n")

if MARK not in source:
    for old, new in PATCHES:
        if source.count(old) != 1:
            raise SystemExit(f"patch_audio.py: {path} does not match, check the library version")
        source = source.replace(old, new)
    path.write_bytes(source.encode("utf-8"))
    print("patch_audio.py: patched ESP32-audioI2S")
