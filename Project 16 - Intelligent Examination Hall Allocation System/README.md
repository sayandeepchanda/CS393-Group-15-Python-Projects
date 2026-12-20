# Project 16 — Intelligent Examination Hall Allocation System

A Python command-line system that assigns examination desks across multiple college halls automatically. It ensures that students sitting immediately next to each other in the same row never write the same subject, seats special-needs students in the front row first, uses as few rooms as possible, and handles absentees or sudden room closures live.

Built using **Python 3** with **zero imports**—only plain lists, 2D grids, and dictionaries.

## Description

Creating exam seating charts by hand is slow and easy to get wrong. Sorting by roll number puts classmates writing the same paper right beside each other, and exam-day surprises (like an absent student or a room becoming unavailable) force staff to redo everything manually.

This program models each exam hall as a **row-by-seat 2D grid**. It fills the largest rooms first so smaller backup rooms stay free until needed, places priority students (`*`) in the earliest safe front-row seats, and balances regular students across subjects so no two side-by-side desks share the same paper.

## Features

- **No Same-Subject Neighbours:** Before seating a student at any desk, the program checks the immediate left and right desks in the same row and blocks any same-subject clash.
- **Front-Row Priority (`*`):** Students who need special seating (`Special: YES`) are assigned to the earliest safe Row 1 desks before regular students are seated.
- **Fewer Open Halls:** Automatically sorts rooms from largest to smallest (`R101: 35` -> `R102: 30` -> `R103: 20`) so smaller backup rooms stay unused whenever possible.
- **Balanced Subject Mixing:** For every empty desk, picks a safe student from whichever exam subject still has the most unseated students. This prevents large departments from clumping at the back of a hall.
- **Live Absentee Replacement:** Marking a student absent frees their exact desk, remembers them so re-running allocation skips them, and fills the seat from the waiting list (priority students first) only if the side neighbours are safe.
- **Live Room Cancellation Recovery:** Closing a room moves the students from the closed room (displaced students) into empty desks in remaining open rooms **without disturbing students already seated in other halls**. Any student who cannot fit moves to the front of the waiting list with an exact reason recorded.
- **Built-In Input Safety Checks:** Blocks empty entries, rejects the reserved roll number `'EMPTY'`, requires semesters between `1` and `8`, requires positive room rows and seats, and prevents duplicate rolls, rooms, or double absences.

## How Data Is Stored

| Variable | Type | What It Holds |
| :--- | :--- | :--- |
| `students` | Dictionary | Each roll number maps to department, semester, subject, and special-seating flag (`YES`/`NO`). |
| `rooms` | List of Dictionaries | Each room stores room number, rows, seats per row, capacity, open/closed status, and a 2D `grid` of roll numbers or `"EMPTY"`. |
| `waiting_list` | List | Ordered roll numbers of students waiting for a seat. |
| `unallocated_reasons` | Dictionary | Exact reason each waiting student could not be seated. |
| `absent_students` | List | Roll numbers marked absent during the session. |

## How It Works

### Primary Seat Allocation Flow (`allocate_seats`)

```mermaid
flowchart TD
    Start["Run Option 4: Seat Allocation"] --> Sort["Sort rooms largest to smallest (R101 -> R102 -> R103)"]
    Sort --> Split["Separate active students (skip absent) into Priority and Regular"]
    Split --> P1["Seat Priority students (*) in earliest safe Row 1 desks"]
    P1 --> P2["For each empty desk, pick a safe student from the largest remaining subject"]
    P2 --> Safe{"Left and right desks have different subject?"}
    Safe -- Yes --> Place["Assign seat and remove from unseated list"]
    Safe -- No --> Skip["Leave desk EMPTY and check next desk"]
    Place --> Left{"Any unseated students left?"}
    Skip --> Left
    Left -- Yes --> WL["Add to waiting list and record exact reason"]
    Left -- No --> Done["Print summary and ready for Option 5 Report"]
    WL --> Done
```

### Room Cancellation Flow (`cancel_room`)

```mermaid
flowchart TD
    CStart["Run Option 7: Cancel a Room (e.g., R102)"] --> Close["Mark room CANCELLED and gather displaced students (priority first)"]
    Close --> Keep["Keep all other open halls (R101) completely untouched"]
    Keep --> Fill["Fill existing EMPTY desks in standby rooms (R103) safely"]
    Fill --> Rem{"Any displaced students still unseated?"}
    Rem -- Yes --> Front["Place them at the front of waiting list with exact reason"]
    Rem -- No --> Rep["Print updated seating report"]
    Front --> Rep
```

### Absentee Replacement Flow (`mark_absent`)

```mermaid
flowchart TD
    AStart["Run Option 6: Mark Student Absent"] --> Rec["Add roll to absent list"]
    Rec --> Seated{"Was student seated?"}
    Seated -- No --> RemWL["Remove from waiting list or mark pending absent"]
    Seated -- Yes --> Vacate["Set exact desk to EMPTY"]
    Vacate --> CheckWL["Scan waiting list (priority first, then regular) for safe neighbour match"]
    CheckWL --> Fit{"Safe match found?"}
    Fit -- Yes --> Swap["Seat waiting student in vacated desk"]
    Fit -- No --> KeepEmpty["Keep desk EMPTY and refresh waiting reasons"]
```

## Run Instructions

### Prerequisites
- **Python 3** (zero external packages required)

### Steps
1. Open a terminal inside the `Project 16 - Intelligent Examination Hall Allocation System` folder.
2. Run:
```bash
python "Project 16 - Intelligent Examination Hall Allocation System.py"
```

## Menu & Usage

```text
========================================================
  EXAMINATION HALL ALLOCATION SYSTEM (PROJECT 16)
========================================================
1. Reset / Load Default Demo Data (65 Students, 3 Rooms)
2. Add Student Manually
3. Add Room Manually
4. Run Seat Allocation
5. Show Full Allocation Report (Seating Charts)
6. Mark Student Absent & Fill from Waiting List
7. Cancel a Room & Redistribute Students
8. Exit
========================================================
```

| Option | Action | What It Does |
| :---: | :--- | :--- |
| `1` | Load Demo Data | Loads 65 students (4 departments, 4 priority) and 3 rooms (`R101: 35`, `R102: 30`, `R103: 20`) |
| `2` | Add Student Manually | Adds a student with roll number, department, semester (`1-8`), subject, and priority (`YES`/`NO`) |
| `3` | Add Room Manually | Adds a new exam hall with room number, rows, and seats per row |
| `4` | Run Seat Allocation | Assigns desks across open rooms using priority and subject-mixing rules |
| `5` | Show Full Report | Prints plain-text room seating charts, seat counts, waiting list, and exact reasons |
| `6` | Mark Student Absent | Frees the absent student's desk and fills it safely from the waiting list |
| `7` | Cancel a Room | Closes a room and moves its students to spare desks without moving other halls |
| `8` | Exit | Closes the program cleanly |

## Sample Run (65 Students, 3 Rooms)

```text
Enter your choice (1-8): 1
DEFAULT DEMO DATA LOADED!
Total Students : 65 (4 Special-Seating Priority)
Total Rooms    : 3 (R101: 35, R102: 30, R103: 20)

Enter your choice (1-8): 4
Seat Allocation Complete! Seated: 65 | Waiting: 0 | Absent Skipped: 0

Enter your choice (1-8): 7
Enter Room Number to Cancel / Mark Unavailable: R102
Room R102 marked CANCELLED! Displaced Students: 30
Redistribution Summary: Reallocated = 20 | Moved to Waiting List = 10

Enter your choice (1-8): 6
Enter Absent Student Roll Number: CSE101
Marked CSE101 as ABSENT. Seat vacated -> Room R101 Row 1 Seat 1
Waiting student ME313 (Subject: ME501 ) allocated to Room R101 Row 1 Seat 1
```

## Function Reference

| Group | Functions |
| :--- | :--- |
| Grid & Safety Checks | `make_empty_grid`, `is_safe_seat`, `count_total_empty_seats` |
| Sorting & Selection | `sort_rooms_by_capacity`, `pick_best_student` |
| Data Setup & Input | `reset_to_default`, `add_student`, `add_room` |
| Core Allocation & Recovery | `allocate_seats`, `mark_absent`, `cancel_room` |
| Reports & Menu | `print_room_seating_map`, `display_report`, `main_menu` |

## Known Limitations & Future Ideas

- **Left & Right Only:** Checks immediate side neighbours in the same row, not front-to-back or diagonal seats.
- **Rectangular Rooms Only:** Assumes uniform rows and columns without blocked desks or pillars.
- **Session-Only Memory:** Data resets when the program closes.
- **Future Improvements:** Saving and reloading seating charts from `.txt` or JSON files, optional front-to-back spacing checks, custom room shapes, and printable student desk slips.
