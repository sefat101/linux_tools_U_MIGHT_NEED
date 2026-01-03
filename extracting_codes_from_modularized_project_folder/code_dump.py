import os
from pathlib import Path

# ============================
# CONFIG (change these)
# ============================

SOURCE_FOLDER = r"C:\CHANGE\THIS\TO\YOUR\src"   # <-- change this
OUTPUT_FILE = "project_code_dump.txt"

# File types to extract
EXTENSIONS = {".cpp", ".h", ".ino"}

# ============================
# SCRIPT
# ============================

def dump_code(source_folder: str, output_file: str, extensions: set[str]):
    source_path = Path(source_folder)

    if not source_path.exists() or not source_path.is_dir():
        print(f"[ERROR] Source folder not found or not a folder: {source_folder}")
        return

    # Clear output file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("")

    print(f"Extracting code from: {source_path}")
    print(f"Saving output to: {output_file}")
    print("--------------------------------------------------")

    count = 0

    # Walk through all files
    for file_path in source_path.rglob("*"):
        if file_path.is_file() and file_path.suffix.lower() in extensions:
            count += 1
            print(f"Processing: {file_path}")

            with open(output_file, "a", encoding="utf-8") as out_f:
                out_f.write("=" * 48 + "\n")
                out_f.write(f" FILE: {file_path}\n")
                out_f.write("=" * 48 + "\n")

                try:
                    content = file_path.read_text(encoding="utf-8", errors="replace")
                    out_f.write(content)
                except Exception as e:
                    out_f.write(f"\n[ERROR READING FILE: {e}]\n")

                out_f.write("\n\n")

    print("--------------------------------------------------")
    print(f"Done! {count} files extracted into {output_file}")


if __name__ == "__main__":
    dump_code(SOURCE_FOLDER, OUTPUT_FILE, EXTENSIONS)
