#!/usr/bin/env python3
"""
File Read & Write Challenge 🖋️ + Error Handling Lab 🧪

- Prompts the user for an input filename.
- Handles common errors (not found, permission denied, unreadable, is a directory).
- Lets the user choose a transformation for the contents.
- Writes the result to a NEW file next to the original, using a safe, non-overwriting name.
"""


import sys
from pathlib import Path

TRANSFORMS = {
    "1": ("Uppercase", lambda s: s.upper()),
    "2": ("Lowercase", lambda s: s.lower()),
    "3": ("Title Case", lambda s: s.title()),
    "4": ("Add line numbers", None),  # handled line-by-line for memory efficiency
}

def prompt_for_file(max_attempts: int = 3) -> Path:
    """Ask the user for a filename up to max_attempts times and validate it."""
    # Use example.txt as the default file
    path = Path("example.txt")
    if not path.exists():
        print(f"Error: The file '{path}' does not exist.")
        sys.exit(1)
    if not path.is_file():
        print(f"Error: '{path}' is not a file.")
        sys.exit(1)
    return path
    """Prompt the user to choose a transformation."""
    print("\nChoose a transformation:")
    for key, (label, _) in TRANSFORMS.items():
        print(f"  {key}. {label}")
    choice = input("Enter 1, 2, 3, or 4: ").strip()
    return choice if choice in TRANSFORMS else "1"  # default to Uppercase

def unique_output_path(inp: Path, suffix: str = "_modified", ext: str | None = None) -> Path:
    """
    Create a non-overwriting output path.
    example: notes.txt -> notes_modified.txt (or notes_modified (1).txt if taken)
    """
    stem = inp.stem
    parent = inp.parent
    ext = ext if ext is not None else inp.suffix or ".txt"
    candidate = parent / f"{stem}{suffix}{ext}"
    n = 1
    while candidate.exists():
        candidate = parent / f"{stem}{suffix} ({n}){ext}"
        n += 1
    return candidate

def transform_whole_text(text: str, choice: str) -> str:
    """Apply whole-file transforms that don't need line numbers."""
    label, func = TRANSFORMS[choice]
    if func is None:
        raise ValueError("Line-numbering is handled per-line.")
    return func(text)

def process_file(inp: Path, choice: str) -> Path:
    """Read, transform, and write to a safe new file. Returns the output path."""
    out_path = unique_output_path(inp)

    if choice == "4":
        # Stream line-by-line to handle large files and add numbers without huge memory use
        try:
            with inp.open("r", encoding="utf-8") as fin, out_path.open("w", encoding="utf-8", newline="") as fout:
                for i, line in enumerate(fin, start=1):
                    # Preserve original newlines but prepend numbers
                    if line.endswith("\n"):
                        fout.write(f"{i:6d}: {line}")
                    else:
                        fout.write(f"{i:6d}: {line}\n")
        except PermissionError:
            print("❌ Permission denied while reading or writing. Check file permissions.")
            sys.exit(1)
        except UnicodeDecodeError:
            print("❌ Input file is not valid UTF-8 text.")
            sys.exit(1)
        except OSError as e:
            print(f"❌ OS error during processing: {e}")
            sys.exit(1)
        return out_path

    # Whole-file transforms
    try:
        with inp.open("r", encoding="utf-8") as fin:
            text = fin.read()
        text = transform_whole_text(text, choice)
        with out_path.open("w", encoding="utf-8", newline="") as fout:
            fout.write(text)
        return out_path
    except PermissionError:
        print("❌ Permission denied while reading or writing. Check file permissions.")
        sys.exit(1)
    except UnicodeDecodeError:
        print("❌ Input file is not valid UTF-8 text.")
        sys.exit(1)
    except OSError as e:
        print(f"❌ OS error during processing: {e}")
        sys.exit(1)

def main():
    print("📄 File Read & Write Challenge + Error Handling Lab")
    inp = prompt_for_file()
    choice = prompt_for_transform()
    label = TRANSFORMS[choice][0]
    print(f"\n➡️ Applying: {label}")
    out_path = process_file(inp, choice)
    print(f"✅ Done! Wrote modified file to:\n   {out_path}")

def prompt_for_transform() -> str:
    """Prompt the user to choose a transformation."""
    print("\nChoose a transformation:")
    for key, (label, _) in TRANSFORMS.items():
        print(f"  {key}. {label}")
    choice = input("Enter 1, 2, 3, or 4: ").strip()
    return choice if choice in TRANSFORMS else "1"  # default to Uppercase
if __name__ == "__main__":
    main()
