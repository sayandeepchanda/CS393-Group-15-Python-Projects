# Project 15 — File Organizer Script

A Python command-line tool that cleans up messy folders by sorting loose files into **9 neat categories** automatically. It checks important words in filenames before file endings, lets you preview changes before anything moves, protects duplicate files from being overwritten, and gives you a one-click Undo.

Built using **Python 3** with only built-in modules (`os` and `shutil`)—no extra downloads required.

## Description

Download and study folders quickly fill up with bills, assignments, photos, code files, and zip archives all mixed together. Basic file sorters only look at file endings (like `.pdf`), which sends important bills into a generic `Documents` folder and risks overwriting older files with the same name.

This script solves that using a **3-step sorting rule**:
1. **Important Words First:** Files containing `invoice` or `bill` go to `Finance/`, and files containing `assignment` or `syllabus` go to `Academics/`.
2. **12 Common File Types Next:** Matches `.pdf`, `.docx`, `.txt`, `.xlsx`, `.jpg`, `.jpeg`, `.png`, `.py`, `.c`, `.mp3`, `.mp4`, and `.zip` into 6 category folders.
3. **Default Fallback:** Any unknown file type goes safely into `Others/`.

## Features

- **Safe Startup:** Starts with `Target Folder: Not Selected` so no folder is ever touched by mistake. If you paste a folder path with quotes around it, the script strips the quotes automatically.
- **Preview Before Moving (Dry Run):** Option 2 shows exactly how many files will go into each folder without moving a single file on disk.
- **Zero File Overwrites:** If a file with the same name already exists in the destination folder, the script keeps the older file safe and renames the new copy with `_1`, `_2`, etc. (even for names with multiple dots like `report.v2.pdf`).
- **One-Click Undo:** Every moved file's old and new location is saved during the session. Selecting Option 4 moves every file back to the main folder in reverse order—including renamed duplicates.
- **Built-In Sample Test Folder:** Option 5 creates (or resets) a `Demo_Clutter` folder with 15 mixed test files plus an existing `Documents/notes.pdf` so you can test every feature right away.
- **Skips Subfolders & Locked Files:** Only organizes loose files in the chosen folder and safely skips any file that is currently open or locked instead of crashing.

## Category Mapping

| Priority | Rule | Matches | Destination Folder |
| :---: | :--- | :--- | :--- |
| **1st** | Important Words | `invoice`, `bill` | `Finance/` |
| **1st** | Important Words | `assignment`, `syllabus` | `Academics/` |
| **2nd** | File Endings | `.pdf`, `.docx`, `.txt`, `.xlsx` | `Documents/` |
| **2nd** | File Endings | `.jpg`, `.jpeg`, `.png` | `Images/` |
| **2nd** | File Endings | `.py`, `.c` | `Code/` |
| **2nd** | File Endings | `.mp3` | `Audio/` |
| **2nd** | File Endings | `.mp4` | `Videos/` |
| **2nd** | File Endings | `.zip` | `Archives/` |
| **3rd** | Fallback | Any other file ending | `Others/` |

## How It Works

### File Sorting & Safe Move Flow

```mermaid
flowchart TD
    Start["Pick next loose file in folder"] --> Word{"Important word in filename?"}
    Word -- Yes --> Pri["Choose Finance/ or Academics/"]
    Word -- No --> Ext{"Known file ending?"}
    Ext -- Yes --> Cat["Choose Documents/, Images/, Code/, Audio/, Videos/, or Archives/"]
    Ext -- No --> Oth["Choose Others/"]

    Pri --> Dup
    Cat --> Dup
    Oth --> Dup

    Dup{"Same filename already exists?"}
    Dup -- No --> Move["Move file to destination folder"]
    Dup -- Yes --> Num["Add _1, _2, ... until name is free"]
    Num --> Dup

    Move --> Save["Save old and new path for Undo"]
```

### One-Click Undo Flow

```mermaid
flowchart LR
    M3["Last moved: Others/unknown_data.xyz"] --> R1["1st restored -> Root/unknown_data.xyz"]
    M2["Renamed copy: Documents/notes_1.pdf"] --> R2["Renamed copy -> Root/notes.pdf"]
    M1["First moved: Finance/invoice_march.pdf"] --> R3["Last restored -> Root/invoice_march.pdf"]
```

## Run Instructions

### Prerequisites
- **Python 3** (no external packages needed)

### Steps
1. Open a terminal inside the `Project 15 - File Organizer Script` folder.
2. Run:
```bash
python "Project 15 - File Organizer Script.py"
```

## Menu & Usage

```text
==========================================
   FILE ORGANIZER SYSTEM (PROJECT 15)
==========================================
Target Folder: Not Selected
1. Select Target Folder
2. Preview Organization (Dry Run)
3. Organize Files Now
4. Undo Last Organization
5. Create / Reset Sample Test Folder
6. Exit
==========================================
```

| Option | Action | What It Does |
| :---: | :--- | :--- |
| `1` | Select Target Folder | Lets you enter any real folder path on your computer |
| `2` | Preview Organization | Shows folder-by-folder file counts without moving anything |
| `3` | Organize Files Now | Creates needed folders, moves loose files safely, and records Undo history |
| `4` | Undo Last Organization | Moves all files from the last run back to the main folder |
| `5` | Create / Reset Sample Test Folder | Builds a fresh `Demo_Clutter` folder with 15 mixed files + `Documents/notes.pdf` |
| `6` | Exit | Closes the program cleanly |

## Sample Run (`Demo_Clutter`)

```text
Enter your choice (1-6): 2
No target folder selected! Use Option 1 to select a folder (or Option 5 for a sample folder).

Enter your choice (1-6): 5
SAMPLE TEST FOLDER CREATED!
Folder Name : Demo_Clutter
Total Files : 15

Enter your choice (1-6): 2
--- DRY-RUN PREVIEW (NO FILES MOVED YET) ---
Folder: Finance --> Files: 2
Folder: Academics --> Files: 2
Folder: Documents --> Files: 3
...
Total Files Ready to Organize: 15

Enter your choice (1-6): 3
Moved: invoice_march.pdf --> Finance/invoice_march.pdf
Moved: sem3_syllabus.pdf --> Academics/sem3_syllabus.pdf
Moved: notes.pdf --> Documents/notes_1.pdf
Moved: unknown_data.xyz --> Others/unknown_data.xyz
Organization Complete! Total Files Moved: 15

Enter your choice (1-6): 4
Undo Complete! Total Files Restored: 15
```

## Function Reference

| Function | Purpose |
| :--- | :--- |
| `get_only_files(folder)` | Returns only loose files in the folder and ignores subfolders |
| `get_category(filename)` | Decides the target folder using the 3-step sorting rule |
| `get_safe_name(dest_folder, filename)` | Adds `_1`, `_2`, etc. if a same-name file already exists |
| `is_valid_target(target_dir)` | Checks that a real folder is selected before running |
| `select_target_folder(current_dir)` | Reads and validates a folder path from the user |
| `preview_files(target_dir)` | Counts and prints destination folders without moving files |
| `organize_files(target_dir)` | Moves files safely and saves paths for Undo |
| `undo_last_run()` | Restores all moved files in reverse order |
| `setup_sample_folder(sample_dir, current_dir)` | Creates or resets the 15-file `Demo_Clutter` test folder |
| `main_menu()` | Runs the 6-option menu loop |

## Known Limitations & Future Ideas

- **Top Folder Only:** Only sorts loose files inside the chosen folder; files inside nested subfolders are left alone.
- **Simple Word Matching:** Any filename containing a priority word (like `billing_photo.jpg`) goes to that priority folder.
- **Session-Only Undo:** Undo history clears when you close the program, and empty folders created during sorting are kept after Undo.
- **Future Improvements:** Optional nested subfolder scanning, customizable rules in a settings file, saved Undo history on disk, and a simple desktop window.
