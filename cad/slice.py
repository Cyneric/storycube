"""Build ElegooSlicer project files (one per plate) for the Centauri Carbon 2.

Resolves the system presets of the installed ElegooSlicer into flat JSON files,
applies the overrides below and calls the slicer CLI. Run after storycube.py:

    uv run python cad/slice.py [plate ...]

Output: cad/out/print/*.3mf, open them in ElegooSlicer and send from there.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

SLICER = Path(r"C:\Program Files\ElegooSlicer\elegoo-slicer.exe")
SYSTEM = Path(os.environ["APPDATA"]) / "ElegooSlicer" / "system" / "Elegoo"

MACHINE = "Elegoo Centauri Carbon 2 0.4 nozzle"
PROCESS = "0.20mm Standard @Elegoo CC2 0.4 nozzle"
PETG = "Elegoo PETG @ECC2"
TPU = "Elegoo TPU 95A @ECC2"
PLA = "Elegoo PLA @ECC2"

PETG_PROCESS = {
    "curr_bed_type": "Textured PEI Plate",
    "wall_loops": "4",
    "sparse_infill_density": "15%",
    "sparse_infill_pattern": "gyroid",
    "top_shell_layers": "5",
    "bottom_shell_layers": "4",
    "enable_support": "0",
    "enable_prime_tower": "0",
}
TPU_PROCESS = {
    "curr_bed_type": "Textured PEI Plate",
    "wall_loops": "3",
    "sparse_infill_density": "20%",
    "sparse_infill_pattern": "gyroid",
    "enable_support": "0",
    "enable_prime_tower": "0",
}
BRIM = {"brim_type": "outer_only", "brim_width": "5"}

# plate name: (filament, process overrides, parts)
PLATES = {
    "1_test_petg": (
        PETG,
        {**PETG_PROCESS, **BRIM},
        [
            "test_body_corner",
            "test_lid_corner",
            "test_back_wall",
            "test_lid_controls",
            "test_standoff",
        ],
    ),
    "2_test_tpu": (TPU, TPU_PROCESS, ["test_bumper_corner"]),
    "3_body_petg": (PETG, {**PETG_PROCESS, **BRIM}, ["body"]),
    "4_lid_cup_clamp_petg": (
        PETG,
        PETG_PROCESS,
        ["lid", "speaker_cup", "rfid_clamp"],
    ),
    "5_bumper_top_tpu": (TPU, TPU_PROCESS, ["bumper_top"]),
    "4b_speaker_cup_v2_petg": (PETG, PETG_PROCESS, ["speaker_cup"]),
    "6_bumper_bottom_tpu": (TPU, TPU_PROCESS, ["bumper_bottom"]),
    # Card rack from card_rack.py, lying on its closed left wall.
    "7_card_rack_test_petg": (PETG, {**PETG_PROCESS, **BRIM}, ["card_rack_test"]),
    "8_card_rack_petg": (PETG, {**PETG_PROCESS, **BRIM}, ["card_rack"]),
    # The rack stays indoors and takes no load, so PLA works as well.
    "7_card_rack_test_pla": (PLA, PETG_PROCESS, ["card_rack_test"]),
    "8_card_rack_pla": (PLA, PETG_PROCESS, ["card_rack"]),
    # Card box from card_box.py: box on its floor, lid on its top.
    "9_card_box_pla": (PLA, PETG_PROCESS, ["card_box", "card_box_lid"]),
    # Two sets on one plate, one box per Storycube. Up to four fit.
    "9_card_box_x2_pla": (PLA, PETG_PROCESS, ["card_box", "card_box_lid"] * 2),
    "9_card_box_x4_pla": (PLA, PETG_PROCESS, ["card_box", "card_box_lid"] * 4),
}


def index_presets():
    presets = {}
    for path in SYSTEM.rglob("*.json"):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if isinstance(data, dict) and "name" in data:
            presets[data["name"]] = data
    return presets


def flatten(presets, name):
    data = presets[name]
    parent = data.get("inherits")
    merged = flatten(presets, parent) if parent else {}
    merged.update({k: v for k, v in data.items() if k != "inherits"})
    return merged


def write_preset(presets, name, overrides, path):
    data = flatten(presets, name)
    data.update(overrides)
    data["from"] = "system"
    data["instantiation"] = "true"
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return path


def main():
    root = Path(__file__).parent / "out"
    work = root / "print"
    work.mkdir(parents=True, exist_ok=True)
    presets = index_presets()
    machine = write_preset(presets, MACHINE, {}, work / "machine.json")

    failed = False
    only = sys.argv[1:]  # optional plate names, default all
    for plate, (filament, overrides, parts) in PLATES.items():
        if only and plate not in only:
            continue
        process = write_preset(presets, PROCESS, overrides, work / f"{plate}_process.json")
        fil = write_preset(presets, filament, {}, work / f"{plate}_filament.json")
        cmd = [
            str(SLICER),
            "--load-settings",
            f"{machine};{process}",
            "--load-filaments",
            str(fil),
            "--arrange",
            "1",
            "--orient",
            "0",
            "--slice",
            "0",
            "--outputdir",
            str(work),
            "--export-3mf",
            f"{plate}.3mf",
            *[str(root / f"{p}.stl") for p in parts],
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        ok = result.returncode == 0 and (work / f"{plate}.3mf").exists()
        failed |= not ok
        print(f"{plate:30s} exit={result.returncode} {'ok' if ok else 'FAILED'}")
        if not ok:
            print((result.stdout + result.stderr)[-2000:])
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
