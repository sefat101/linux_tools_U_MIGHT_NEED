# Project Code Dump Tool (Python & Bash)

A simple Python & Bash utility that scans a source directory (e.g., `src/`) and extracts code from selected file types (default: `.cpp`, `.h`, `.ino`) into a single text file.

This is useful when you want to:
- share your full project code easily
- archive or print a full codebase snapshot

---

## ✅ Features

- Works on **Windows, Linux, and macOS**
- Recursively scans a folder and finds matching file extensions
- Dumps all code into one output file with clear file headers
- Handles encoding errors safely (`errors="replace"`)

---

## 📂 Output Example

Each file is included like this inside the output:

## Run in bash 
- ./[FILE_NAME]
- but before execute - chmod +777 [file_name]

##Run in python 
- python3 ode_dump.py

  before all this please edit your file name in the code 
