"""
Add learning-order prefix (01-, 02-, ...) to each topic folder inside the 12 phase folders.
Run from materials/ directory. Safe to re-run: skips folders that already have NN- prefix.
"""
import os
import re
from pathlib import Path

from move_to_phases import PHASE_FOLDERS, PHASE_TOPICS, ROOT

# Folders that already have numeric prefix (e.g. 01-xxx) are left as-is
ALREADY_NUMBERED = re.compile(r"^\d{2,3}-.+").match


def get_ordered_names(phase_num: int, phase_path: Path) -> list[str]:
    """Return ordered list of topic folder names for this phase."""
    if phase_num <= 11:
        return list(PHASE_TOPICS[phase_num])
    # Phase 12: alphabetical order
    subdirs = [d.name for d in phase_path.iterdir() if d.is_dir() and not d.name.startswith(".")]
    return sorted(subdirs)


def main():
    for phase_num, phase_name in enumerate(PHASE_FOLDERS, start=1):
        phase_path = ROOT / phase_name
        if not phase_path.is_dir():
            continue
        ordered = get_ordered_names(phase_num, phase_path)
        if not ordered:
            continue
        n = len(ordered)
        pad = 3 if n >= 100 else 2
        fmt = f"{{:0{pad}d}}"

        # Build current name -> target name (NN-name). Skip already numbered.
        renames = []
        for i, name in enumerate(ordered):
            if ALREADY_NUMBERED(name):
                continue
            num_str = fmt.format(i + 1)
            new_name = f"{num_str}-{name}"
            old_path = phase_path / name
            if not old_path.is_dir():
                continue
            if old_path.name == new_name:
                continue
            renames.append((old_path, phase_path / new_name, name, new_name))

        # Two-step rename to avoid conflicts: first to temp, then to final
        temp_renames = []
        for old_path, new_path, _old_name, new_name in renames:
            if new_path.exists():
                continue
            temp_name = f"__{new_name}__"
            temp_path = phase_path / temp_name
            temp_renames.append((old_path, temp_path, new_path))

        for old_path, temp_path, new_path in temp_renames:
            try:
                old_path.rename(temp_path)
                print(f"  temp: {phase_name}/{old_path.name} -> {temp_path.name}")
            except Exception as e:
                print(f"  error temp rename {old_path}: {e}")

        for _old_path, temp_path, new_path in temp_renames:
            if not temp_path.exists():
                continue
            try:
                temp_path.rename(new_path)
                print(f"  final: {phase_name}/{temp_path.name} -> {new_path.name}")
            except Exception as e:
                print(f"  error final rename {temp_path}: {e}")

        if renames:
            print(f"{phase_name}: {len(renames)} folders numbered.")
    print("Done.")


if __name__ == "__main__":
    main()
