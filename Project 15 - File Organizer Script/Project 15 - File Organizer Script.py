# Project 15: File Organizer Script (Group 15 - CS 393 Python Lab)
# Sorts files by priority keywords & extensions with folder selection, preview & undo.

import os
import shutil

# Dictionary 1: Priority words in file names (checked FIRST)
KEYWORD_RULES = {
    "invoice": "Finance",
    "bill": "Finance",
    "assignment": "Academics",
    "syllabus": "Academics"
}

# Dictionary 2: File extensions mapped to folder names (checked SECOND)
EXTENSION_MAP = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".xlsx": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".py": "Code",
    ".c": "Code",
    ".mp3": "Audio",
    ".mp4": "Videos",
    ".zip": "Archives"
}

# Two simple lists to remember moved files for Undo
old_paths = []
new_paths = []


# ---------------- 1. GET ONLY FILES (SKIP SUBFOLDERS) ---------------- #
def get_only_files(folder):
    all_items = os.listdir(folder)
    file_list = []
    for item in all_items:
        full_path = os.path.join(folder, item)
        if os.path.isfile(full_path):
            file_list.append(item)
    return file_list


# ---------------- 2. FIND TARGET CATEGORY ---------------- #
def get_category(filename):
    lower_name = filename.lower()

    # Step 1: Check priority keywords first
    for word in KEYWORD_RULES:
        if word in lower_name:
            return KEYWORD_RULES[word]

    # Step 2: Check file extension using string split
    if "." in lower_name:
        parts = lower_name.split(".")
        ext = "." + parts[-1]
        if ext in EXTENSION_MAP:
            return EXTENSION_MAP[ext]

    # Step 3: Unknown extension goes to Others
    return "Others"


# ---------------- 3. PREVENT FILE OVERWRITE ---------------- #
def get_safe_name(dest_folder, filename):
    target_path = os.path.join(dest_folder, filename)
    if not os.path.exists(target_path):
        return filename

    # Split into base name and last extension (safe for multi-dot and dot-files)
    if "." in filename and filename[0] != ".":
        parts = filename.split(".")
        ext = "." + parts.pop()
        base_name = ".".join(parts)
    else:
        base_name = filename
        ext = ""

    # Add _1, _2, _3 until we find a free name
    count = 1
    while os.path.exists(target_path):
        new_name = base_name + "_" + str(count) + ext
        target_path = os.path.join(dest_folder, new_name)
        count = count + 1
    return new_name


# ---------------- 4. VALIDATE TARGET FOLDER ---------------- #
def is_valid_target(target_dir):
    if target_dir == "":
        print()
        print("No target folder selected! Use Option 1 to select a folder (or Option 5 for a sample folder).")
        return False
    if not os.path.exists(target_dir) or os.path.isfile(target_dir):
        print()
        print("Selected folder does not exist! Please select a valid folder using Option 1.")
        return False
    return True


# ---------------- 5. SELECT TARGET FOLDER ---------------- #
def select_target_folder(current_dir):
    print()
    print("--- SELECT TARGET FOLDER ---")
    new_dir = input("Enter folder path to organize: ").strip()
    if len(new_dir) >= 2 and new_dir[0] == new_dir[-1] and (new_dir[0] == '"' or new_dir[0] == "'"):
        new_dir = new_dir[1:-1].strip()
    if new_dir == "":
        print("Folder path cannot be empty! Keeping current selection.")
        return current_dir
    if not os.path.exists(new_dir) or os.path.isfile(new_dir):
        print("Invalid folder path! Please enter an existing directory.")
        return current_dir

    print("Target folder selected:", new_dir)
    return new_dir


# ---------------- 6. DRY-RUN PREVIEW ---------------- #
def preview_files(target_dir):
    if not is_valid_target(target_dir):
        return

    file_list = get_only_files(target_dir)
    if len(file_list) == 0:
        print()
        print("No loose files found to preview.")
        return

    counts = {}
    for fname in file_list:
        category = get_category(fname)
        if category in counts:
            counts[category] = counts[category] + 1
        else:
            counts[category] = 1

    print()
    print("--- DRY-RUN PREVIEW (NO FILES MOVED YET) ---")
    for folder in counts:
        print("Folder:", folder, "--> Files:", counts[folder])
    print("Total Files Ready to Organize:", len(file_list))


# ---------------- 7. ORGANIZE FILES ---------------- #
def organize_files(target_dir):
    if not is_valid_target(target_dir):
        return

    file_list = get_only_files(target_dir)
    if len(file_list) == 0:
        print()
        print("Nothing to organize! Folder is already clean.")
        return

    old_paths.clear()
    new_paths.clear()
    moved_count = 0

    for fname in file_list:
        old_p = os.path.join(target_dir, fname)
        category = get_category(fname)
        dest_folder = os.path.join(target_dir, category)
        try:
            if not os.path.exists(dest_folder):
                os.mkdir(dest_folder)
            safe_name = get_safe_name(dest_folder, fname)
            new_p = os.path.join(dest_folder, safe_name)
            os.rename(old_p, new_p)
            old_paths.append(old_p)
            new_paths.append(new_p)
            moved_count = moved_count + 1
            print("Moved:", fname, "-->", category + "/" + safe_name)
        except OSError:
            print("Skipped (could not move):", fname)

    print()
    print("Organization Complete! Total Files Moved:", moved_count)


# ---------------- 8. UNDO LAST ORGANIZATION ---------------- #
def undo_last_run():
    if len(old_paths) == 0:
        print()
        print("Nothing to undo!")
        return

    restored_count = 0
    while len(old_paths) > 0:
        old_p = old_paths.pop()
        new_p = new_paths.pop()
        if os.path.exists(new_p) and not os.path.exists(old_p):
            try:
                os.rename(new_p, old_p)
                restored_count = restored_count + 1
            except OSError:
                print("Skipped (could not restore):", new_p)

    print()
    print("Undo Complete! Total Files Restored:", restored_count)


# ---------------- 9. CREATE / RESET SAMPLE TEST FOLDER ---------------- #
def setup_sample_folder(sample_dir, current_dir):
    # Step 1: Delete old sample folder if it exists, then create a fresh one
    try:
        if os.path.exists(sample_dir):
            print()
            print("Existing sample folder found. Resetting folder...")
            shutil.rmtree(sample_dir)
        os.mkdir(sample_dir)
    except OSError:
        print()
        print("Could not reset sample folder! Close any open files inside '" + sample_dir + "' and try again.")
        return current_dir

    old_paths.clear()
    new_paths.clear()

    # Step 2: Create 15 mixed sample files
    sample_files = [
        "invoice_march.pdf", "electricity_bill.txt", "coa_assignment.docx",
        "sem3_syllabus.pdf", "notes.pdf", "project_report.txt",
        "marks_sheet.xlsx", "campus_photo.jpg", "waveform_capture.png",
        "main_program.py", "linked_list.c", "ringtone.mp3",
        "demo_video.mp4", "backup_files.zip", "unknown_data.xyz"
    ]
    for fname in sample_files:
        fpath = os.path.join(sample_dir, fname)
        f = open(fpath, "w")
        f.write("Sample data inside " + fname)
        f.close()

    # Step 3: Pre-create Documents/notes.pdf to verify duplicate-safe renaming
    docs_folder = os.path.join(sample_dir, "Documents")
    os.mkdir(docs_folder)
    existing_note = os.path.join(docs_folder, "notes.pdf")
    f = open(existing_note, "w")
    f.write("Existing notes file that must not be overwritten")
    f.close()

    print()
    print("========================================================")
    print("SAMPLE TEST FOLDER CREATED!")
    print("Folder Name :", sample_dir)
    print("Total Files :", len(sample_files))
    print("========================================================")
    return sample_dir


# ---------------- 10. MAIN MENU ---------------- #
def main_menu():
    target_dir = ""
    choice = ""

    while choice != "6":
        print()
        print("==========================================")
        print("   FILE ORGANIZER SYSTEM (PROJECT 15)")
        print("==========================================")
        if target_dir == "":
            print("Target Folder: Not Selected")
        else:
            print("Target Folder:", target_dir)
        print("1. Select Target Folder")
        print("2. Preview Organization (Dry Run)")
        print("3. Organize Files Now")
        print("4. Undo Last Organization")
        print("5. Create / Reset Sample Test Folder")
        print("6. Exit")
        print("==========================================")

        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            target_dir = select_target_folder(target_dir)
        elif choice == "2":
            preview_files(target_dir)
        elif choice == "3":
            organize_files(target_dir)
        elif choice == "4":
            undo_last_run()
        elif choice == "5":
            target_dir = setup_sample_folder("Demo_Clutter", target_dir)
        elif choice == "6":
            print("Exiting File Organizer.")
        else:
            print("Invalid choice! Please enter 1 to 6.")


# Start the program
main_menu()
