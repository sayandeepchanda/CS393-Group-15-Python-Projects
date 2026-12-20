"""
Project 16 (Project 1): Intelligent Examination Hall Allocation System
Group 15 - Python Lab (CS 393), 3rd Semester CSE
Pure Lists, 2D Grids, and Dictionaries (Zero External Imports)
Note: Saving and loading data via .txt files is planned under Future Scope.
"""

# Student records by Roll Number:
# roll_no -> {"dept": ..., "sem": ..., "subject": ..., "special": "YES"/"NO"}
students = {}

# List of rooms: room_no, rows, cols, capacity, available, grid (2D list)
rooms = []

# Waiting list of unallocated roll numbers and exact failure reasons
waiting_list = []
unallocated_reasons = {}

# Roll numbers marked absent (skipped if allocation runs again)
absent_students = []


# ---------------- 1. CREATE EMPTY 2D SEATING GRID ---------------- #
def make_empty_grid(rows, cols):
    grid = []
    for r in range(rows):
        row_seats = []
        for c in range(cols):
            row_seats.append("EMPTY")
        grid.append(row_seats)
    return grid


# ---------------- 2. CHECK IF A SEAT IS SAFE (NO ADJACENT SAME SUBJECT) ---------------- #
def is_safe_seat(room, r, c, subject):
    grid = room["grid"]
    cols = room["cols"]

    # Check immediate left neighbor in the same row
    if c > 0:
        left_roll = grid[r][c - 1]
        if left_roll != "EMPTY" and students[left_roll]["subject"] == subject:
            return False

    # Check immediate right neighbor in the same row
    if c < cols - 1:
        right_roll = grid[r][c + 1]
        if right_roll != "EMPTY" and students[right_roll]["subject"] == subject:
            return False

    return True


# ---------------- 3. SORT ROOMS BY LARGEST CAPACITY FIRST ---------------- #
def sort_rooms_by_capacity():
    # Simple bubble sort: biggest rooms first to minimize total rooms used
    n = len(rooms)
    for i in range(n):
        for j in range(0, n - i - 1):
            if rooms[j]["capacity"] < rooms[j + 1]["capacity"]:
                temp = rooms[j]
                rooms[j] = rooms[j + 1]
                rooms[j + 1] = temp


# ---------------- 4. COUNT EMPTY SEATS IN ALL OPEN ROOMS ---------------- #
def count_total_empty_seats():
    empty_count = 0
    for room in rooms:
        if room["available"]:
            for r in range(room["rows"]):
                for c in range(room["cols"]):
                    if room["grid"][r][c] == "EMPTY":
                        empty_count = empty_count + 1
    return empty_count


# ---------------- 5. PICK BEST STUDENT FOR A SEAT (GREEDY HEURISTIC) ---------------- #
def pick_best_student(candidate_list, room, r, c):
    # Count how many unseated students remain for each subject
    subject_counts = {}
    for roll in candidate_list:
        subj = students[roll]["subject"]
        if subj in subject_counts:
            subject_counts[subj] = subject_counts[subj] + 1
        else:
            subject_counts[subj] = 1

    # Pick a safe student whose subject has the highest remaining count
    best_roll = ""
    best_count = -1
    for roll in candidate_list:
        subj = students[roll]["subject"]
        if is_safe_seat(room, r, c, subj) and subject_counts[subj] > best_count:
            best_count = subject_counts[subj]
            best_roll = roll

    return best_roll


# ---------------- 6. DRAW UNIFORM SEATING CHART FOR ONE ROOM ---------------- #
def print_room_seating_map(room):
    cols = room["cols"]
    cell_w = 17

    border_line = "       +"
    for c in range(cols):
        border_line = border_line + ("-" * cell_w) + "+"

    table_width = cols * (cell_w + 1) + 1
    print("       " + "[ FRONT : INVIGILATOR DESK ]".center(table_width))

    col_header = "       |"
    for c in range(cols):
        col_header = col_header + ("Seat " + str(c + 1)).center(cell_w) + "|"

    print(border_line)
    print(col_header)
    print(border_line)

    room_occupied = 0
    for r in range(room["rows"]):
        line_top = ("Row " + str(r + 1)).ljust(7) + "|"
        line_bot = "       |"

        for c in range(cols):
            seat_val = room["grid"][r][c]
            if seat_val == "EMPTY":
                top_text = "--- EMPTY ---"
                bot_text = ""
            else:
                subj = students[seat_val]["subject"]
                dept = students[seat_val]["dept"]
                if students[seat_val]["special"] == "YES":
                    top_text = seat_val + " (*)"
                else:
                    top_text = seat_val
                bot_text = subj + " | " + dept
                room_occupied = room_occupied + 1

            # Keep cell text inside borders even for long roll numbers or codes
            if len(top_text) > 15:
                top_text = top_text[:13] + ".."
            if len(bot_text) > 15:
                bot_text = bot_text[:13] + ".."

            line_top = line_top + top_text.center(cell_w) + "|"
            line_bot = line_bot + bot_text.center(cell_w) + "|"

        print(line_top)
        print(line_bot)
        print(border_line)

    return room_occupied


# ---------------- 7. RESET / LOAD DEFAULT DEMO DATA ---------------- #
def reset_to_default():
    if len(students) > 0 or len(rooms) > 0:
        print()
        confirm = input("Erase all current data and load default demo data? (YES/NO): ").strip().upper()
        if confirm != "YES":
            print("Reset cancelled. Current data kept.")
            return

    students.clear()
    rooms.clear()
    waiting_list.clear()
    unallocated_reasons.clear()
    absent_students.clear()

    # 3 Exam Rooms entered unsorted on purpose to test capacity sorting (Total = 85 seats)
    demo_rooms = [
        ["R102", 6, 5],
        ["R101", 7, 5],
        ["R103", 5, 4]
    ]
    for item in demo_rooms:
        r_no = item[0]
        r_rows = item[1]
        r_cols = item[2]
        rooms.append({
            "room_no": r_no,
            "rows": r_rows,
            "cols": r_cols,
            "capacity": r_rows * r_cols,
            "available": True,
            "grid": make_empty_grid(r_rows, r_cols)
        })

    # 65 students across 4 departments; first student of each department gets Special priority
    dept_batches = [
        ["CSE", 101, 20, 3, "CS301"],
        ["ECE", 201, 18, 3, "EC301"],
        ["ME",  301, 15, 5, "ME501"],
        ["IT",  401, 12, 5, "IT501"]
    ]
    for batch in dept_batches:
        dept = batch[0]
        start_num = batch[1]
        count = batch[2]
        sem = batch[3]
        subj = batch[4]

        for i in range(count):
            roll = dept + str(start_num + i)
            if i == 0:
                is_special = "YES"
            else:
                is_special = "NO"
            students[roll] = {"dept": dept, "sem": sem, "subject": subj, "special": is_special}

    print()
    print("========================================================")
    print("DEFAULT DEMO DATA LOADED!")
    print("Total Students :", len(students), "(4 Special-Seating Priority)")
    print("Total Rooms    :", len(rooms), "(R101: 35, R102: 30, R103: 20)")
    print("Next Step      : Run Option 4 to allocate seats.")
    print("========================================================")


# ---------------- 8. ADD STUDENT MANUALLY ---------------- #
def add_student():
    print()
    print("--- ADD NEW STUDENT ---")
    roll = input("Enter Roll Number (e.g. CSE121): ").strip().upper()
    if roll == "":
        print("Roll number cannot be empty!")
        return
    if roll == "EMPTY":
        print("Roll number 'EMPTY' is reserved for vacant seats!")
        return
    if roll in students:
        print("Student with this Roll Number already exists!")
        return

    dept = input("Enter Department (e.g. CSE, ECE, ME): ").strip().upper()
    if dept == "":
        print("Department cannot be empty!")
        return

    try:
        sem = int(input("Enter Semester (1 to 8): ").strip())
    except ValueError:
        print("Invalid semester! Please enter a whole number from 1 to 8.")
        return
    if sem < 1 or sem > 8:
        print("Semester must be between 1 and 8!")
        return

    subject = input("Enter Subject Code (e.g. CS301): ").strip().upper()
    if subject == "":
        print("Subject code cannot be empty!")
        return

    special = input("Special Seating Required? (YES/NO): ").strip().upper()
    if special != "YES":
        special = "NO"

    students[roll] = {"dept": dept, "sem": sem, "subject": subject, "special": special}
    print("Student added:", roll, "| Dept:", dept, "| Sem:", sem, "| Subject:", subject, "| Special:", special)


# ---------------- 9. ADD ROOM MANUALLY ---------------- #
def add_room():
    print()
    print("--- ADD NEW ROOM ---")
    room_no = input("Enter Room Number (e.g. R104): ").strip().upper()
    if room_no == "":
        print("Room number cannot be empty!")
        return
    for room in rooms:
        if room["room_no"] == room_no:
            print("Room already exists!")
            return

    try:
        r_rows = int(input("Enter Number of Rows: ").strip())
        r_cols = int(input("Enter Seats per Row: ").strip())
    except ValueError:
        print("Invalid number! Please enter whole numbers.")
        return
    if r_rows <= 0 or r_cols <= 0:
        print("Rows and seats per row must be greater than 0!")
        return

    rooms.append({
        "room_no": room_no,
        "rows": r_rows,
        "cols": r_cols,
        "capacity": r_rows * r_cols,
        "available": True,
        "grid": make_empty_grid(r_rows, r_cols)
    })
    print("Room added:", room_no, "| Layout:", r_rows, "x", r_cols, "| Capacity:", r_rows * r_cols)


# ---------------- 10. ALLOCATE SEATS TO ALL STUDENTS ---------------- #
def allocate_seats():
    if len(students) == 0 or len(rooms) == 0:
        print()
        print("Please load Default Demo Data (Option 1) or add students and rooms first!")
        return

    waiting_list.clear()
    unallocated_reasons.clear()

    open_rooms = 0
    for room in rooms:
        room["grid"] = make_empty_grid(room["rows"], room["cols"])
        if room["available"]:
            open_rooms = open_rooms + 1

    # Step 1: Sort rooms from largest capacity to smallest
    sort_rooms_by_capacity()

    # Step 2: Separate active Special-Seating and Regular students (skip absent)
    special_list = []
    regular_list = []
    for roll in students:
        if roll in absent_students:
            continue
        if students[roll]["special"] == "YES":
            special_list.append(roll)
        else:
            regular_list.append(roll)

    # Step 3: Seat Special-Seating students FIRST (priority in front rows)
    seated_count = 0
    for roll in special_list:
        subj = students[roll]["subject"]
        placed = False
        for room in rooms:
            if room["available"] and not placed:
                for r in range(room["rows"]):
                    if placed:
                        break
                    for c in range(room["cols"]):
                        if room["grid"][r][c] == "EMPTY" and is_safe_seat(room, r, c, subj):
                            room["grid"][r][c] = roll
                            placed = True
                            seated_count = seated_count + 1
                            break
        if not placed:
            waiting_list.append(roll)

    # Step 4: Seat Regular students seat-by-seat using Greedy Most-Frequent Subject
    for room in rooms:
        if room["available"]:
            for r in range(room["rows"]):
                for c in range(room["cols"]):
                    if room["grid"][r][c] == "EMPTY" and len(regular_list) > 0:
                        chosen_roll = pick_best_student(regular_list, room, r, c)
                        if chosen_roll != "":
                            room["grid"][r][c] = chosen_roll
                            regular_list.remove(chosen_roll)
                            seated_count = seated_count + 1

    for roll in regular_list:
        waiting_list.append(roll)

    # Step 5: Record exact failure reason for every unallocated student
    empty_left = count_total_empty_seats()
    for roll in waiting_list:
        subj = students[roll]["subject"]
        if open_rooms == 0:
            unallocated_reasons[roll] = "No open rooms left (All rooms are cancelled)"
        elif empty_left == 0:
            unallocated_reasons[roll] = "All open rooms are full (No vacant seats)"
        else:
            unallocated_reasons[roll] = "Adjacency clash (All remaining empty seats have a " + subj + " neighbor)"

    print()
    print("Seat Allocation Complete! Seated:", seated_count, "| Waiting:", len(waiting_list), "| Absent Skipped:", len(absent_students))
    print("Use Option 5 to view the seating charts.")


# ---------------- 11. DISPLAY FULL ALLOCATION REPORT ---------------- #
def display_report():
    if len(rooms) == 0:
        print()
        print("No rooms available yet!")
        return

    print()
    print("=" * 96)
    print("EXAMINATION HALL SEATING ALLOCATION REPORT".center(96))
    print("=" * 96)

    total_occupied = 0
    total_vacant = 0
    rooms_used = 0
    seated_rolls = []

    for room in rooms:
        if not room["available"]:
            status = "CANCELLED"
        else:
            filled = 0
            for r in range(room["rows"]):
                for c in range(room["cols"]):
                    if room["grid"][r][c] != "EMPTY":
                        filled = filled + 1
                        seated_rolls.append(room["grid"][r][c])
            if filled == 0:
                status = "OPEN (UNUSED)"
            elif filled == room["capacity"]:
                status = "OPEN (FULL)"
            else:
                status = "OPEN (PARTIAL)"

        print()
        print("-" * 96)
        print(" ROOM:", room["room_no"], "| LAYOUT:", room["rows"], "Rows x", room["cols"], "Seats | CAPACITY:", room["capacity"], "| STATUS:", status)
        print("-" * 96)

        if not room["available"]:
            print("       [ ROOM CLOSED - ALL SEATS UNAVAILABLE ]")
            continue

        room_occupied = print_room_seating_map(room)
        room_vacant = room["capacity"] - room_occupied
        print("       Occupied Seats:", room_occupied, "  |   Vacant Seats:", room_vacant)

        total_occupied = total_occupied + room_occupied
        total_vacant = total_vacant + room_vacant
        if room_occupied > 0:
            rooms_used = rooms_used + 1

    # Count registered students not yet seated, waiting, or absent
    pending_count = 0
    for roll in students:
        if roll not in seated_rolls and roll not in waiting_list and roll not in absent_students:
            pending_count = pending_count + 1

    print()
    print("=" * 96)
    print("OVERALL SUMMARY  (Note: (*) = Special-Seating Priority)".center(96))
    print("=" * 96)
    print("  Total Registered Students  :", len(students))
    print("  Rooms Used (with students) :", rooms_used)
    print("  Total Occupied Seats       :", total_occupied)
    print("  Total Vacant Seats         :", total_vacant)
    print("  Total Unallocated (WL)     :", len(waiting_list))
    print("  Pending Allocation         :", pending_count)
    print("  Marked Absent              :", len(absent_students))
    print("-" * 96)

    if pending_count > 0:
        print("  Note:", pending_count, "student(s) are pending allocation. Run Option 4 to assign seats.")

    if len(waiting_list) == 0:
        if pending_count == 0:
            print("  Unallocated / Waiting List : None (All active students seated!)")
        else:
            print("  Unallocated / Waiting List : None (Allocation not run yet for pending students)")
    else:
        print("  UNALLOCATED / WAITING STUDENTS AND REASONS:")
        for roll in waiting_list:
            print("   -", roll, "(Subject:", students[roll]["subject"], ") -->", unallocated_reasons[roll])
    print("=" * 96)


# ---------------- 12. MARK STUDENT ABSENT & FILL FROM WAITING LIST ---------------- #
def mark_absent():
    if len(students) == 0:
        print()
        print("No students registered yet!")
        return

    print()
    absent_roll = input("Enter Absent Student Roll Number: ").strip().upper()
    if absent_roll == "":
        print("Roll number cannot be empty!")
        return
    if absent_roll not in students:
        print("Student", absent_roll, "does not exist!")
        return
    if absent_roll in absent_students:
        print("Student", absent_roll, "is already marked ABSENT!")
        return

    # Step 1: Find the absent student's room, row, and seat
    found_room_idx = -1
    found_r = -1
    found_c = -1
    for i in range(len(rooms)):
        room = rooms[i]
        if room["available"] and found_room_idx == -1:
            for r in range(room["rows"]):
                if found_room_idx != -1:
                    break
                for c in range(room["cols"]):
                    if room["grid"][r][c] == absent_roll:
                        found_room_idx = i
                        found_r = r
                        found_c = c
                        break

    absent_students.append(absent_roll)

    if found_room_idx == -1:
        if absent_roll in waiting_list:
            waiting_list.remove(absent_roll)
            unallocated_reasons.pop(absent_roll)
            print("Marked", absent_roll, "as ABSENT and removed from Waiting List.")
        else:
            print("Marked", absent_roll, "as ABSENT (student was pending allocation).")
        return

    # Step 2: Vacate the seat
    found_room = rooms[found_room_idx]
    found_room["grid"][found_r][found_c] = "EMPTY"
    print("Marked", absent_roll, "as ABSENT. Seat vacated -> Room", found_room["room_no"], "Row", found_r + 1, "Seat", found_c + 1)

    # Step 3: Allocate this vacant seat to a safe waiting student (Special priority first)
    if len(waiting_list) == 0:
        print("Waiting list is empty. Seat remains VACANT.")
        return

    chosen_wait = ""
    for w_roll in waiting_list:
        if students[w_roll]["special"] == "YES" and is_safe_seat(found_room, found_r, found_c, students[w_roll]["subject"]):
            chosen_wait = w_roll
            break

    if chosen_wait == "":
        for w_roll in waiting_list:
            if is_safe_seat(found_room, found_r, found_c, students[w_roll]["subject"]):
                chosen_wait = w_roll
                break

    if chosen_wait != "":
        found_room["grid"][found_r][found_c] = chosen_wait
        waiting_list.remove(chosen_wait)
        unallocated_reasons.pop(chosen_wait)
        print("Waiting student", chosen_wait, "(Subject:", students[chosen_wait]["subject"], ") allocated to Room", found_room["room_no"], "Row", found_r + 1, "Seat", found_c + 1)
    else:
        print("No waiting student could safely take this seat without violating the same-subject adjacency rule.")

    # Step 4: Refresh stale waiting-list reasons if open seats changed
    empty_now = count_total_empty_seats()
    for w_roll in waiting_list:
        old_reason = unallocated_reasons[w_roll]
        w_subj = students[w_roll]["subject"]
        if empty_now > 0 and "No vacant seats" in old_reason:
            unallocated_reasons[w_roll] = "Adjacency clash (All remaining vacant seats have a " + w_subj + " neighbor)"
        elif empty_now == 0 and ("Adjacency" in old_reason or "adjacency" in old_reason):
            unallocated_reasons[w_roll] = "All open rooms are full (No vacant seats)"


# ---------------- 13. CANCEL ROOM & REDISTRIBUTE STUDENTS ---------------- #
def cancel_room():
    if len(rooms) == 0:
        print()
        print("No rooms available!")
        return

    open_count = 0
    print()
    print("Open Rooms:")
    for room in rooms:
        if room["available"]:
            print("  -", room["room_no"], "(Capacity:", room["capacity"], ")")
            open_count = open_count + 1

    if open_count == 0:
        print("  None (All rooms are already cancelled!)")
        return

    target_no = input("Enter Room Number to Cancel / Mark Unavailable: ").strip().upper()
    if target_no == "":
        print("Room number cannot be empty!")
        return

    target_idx = -1
    for i in range(len(rooms)):
        if rooms[i]["room_no"] == target_no and rooms[i]["available"]:
            target_idx = i
            break
    if target_idx == -1:
        print("Room", target_no, "not found or already cancelled!")
        return

    # Step 1: Collect all displaced students and close the room
    target_room = rooms[target_idx]
    displaced_special = []
    displaced_regular = []
    for r in range(target_room["rows"]):
        for c in range(target_room["cols"]):
            seat_val = target_room["grid"][r][c]
            if seat_val != "EMPTY":
                if students[seat_val]["special"] == "YES":
                    displaced_special.append(seat_val)
                else:
                    displaced_regular.append(seat_val)
                target_room["grid"][r][c] = "EMPTY"

    target_room["available"] = False
    open_left = open_count - 1
    total_displaced = len(displaced_special) + len(displaced_regular)
    print()
    print("Room", target_no, "marked CANCELLED! Displaced Students:", total_displaced)
    print("Redistributing displaced students WITHOUT disturbing other rooms...")

    # Keep room scan order largest-capacity-first (does not disturb seated grids)
    sort_rooms_by_capacity()

    # Step 2: Place displaced Special-Seating students first into existing EMPTY seats
    reallocated_count = 0
    failed_displaced = []
    for roll in displaced_special:
        subj = students[roll]["subject"]
        placed = False
        for room in rooms:
            if room["available"] and not placed:
                for r in range(room["rows"]):
                    if placed:
                        break
                    for c in range(room["cols"]):
                        if room["grid"][r][c] == "EMPTY" and is_safe_seat(room, r, c, subj):
                            room["grid"][r][c] = roll
                            placed = True
                            reallocated_count = reallocated_count + 1
                            print("  Reallocated (Priority):", roll, "--> Room", room["room_no"], "Row", r + 1, "Seat", c + 1)
                            break
        if not placed:
            failed_displaced.append(roll)

    # Step 3: Place displaced Regular students into existing EMPTY seats of remaining rooms
    for room in rooms:
        if room["available"]:
            for r in range(room["rows"]):
                for c in range(room["cols"]):
                    if room["grid"][r][c] == "EMPTY" and len(displaced_regular) > 0:
                        chosen_roll = pick_best_student(displaced_regular, room, r, c)
                        if chosen_roll != "":
                            room["grid"][r][c] = chosen_roll
                            displaced_regular.remove(chosen_roll)
                            reallocated_count = reallocated_count + 1
                            print("  Reallocated:", chosen_roll, "--> Room", room["room_no"], "Row", r + 1, "Seat", c + 1)

    for roll in displaced_regular:
        failed_displaced.append(roll)

    # Step 4: Record reasons and put displaced students ahead of older waiting-list students
    empty_left = count_total_empty_seats()
    for roll in failed_displaced:
        if open_left == 0:
            unallocated_reasons[roll] = "Room " + target_no + " cancelled - No open rooms left (All rooms are cancelled)"
        elif empty_left == 0:
            unallocated_reasons[roll] = "Room " + target_no + " cancelled - No vacant seats left in remaining rooms"
        else:
            unallocated_reasons[roll] = "Room " + target_no + " cancelled - Remaining seats violate adjacency rule"

    if len(failed_displaced) > 0:
        new_waiting = failed_displaced + waiting_list
        waiting_list.clear()
        for roll in new_waiting:
            waiting_list.append(roll)

    for w_roll in waiting_list:
        if w_roll in failed_displaced:
            continue
        old_reason = unallocated_reasons[w_roll]
        if open_left == 0:
            unallocated_reasons[w_roll] = "No open rooms left (All rooms are cancelled)"
        elif empty_left == 0 and ("Adjacency" in old_reason or "adjacency" in old_reason):
            unallocated_reasons[w_roll] = "All open rooms are full (No vacant seats)"

    print()
    print("Redistribution Summary: Reallocated =", reallocated_count, "| Moved to Waiting List =", total_displaced - reallocated_count)
    print()
    print("--- MODIFIED SEATING ARRANGEMENT AFTER ROOM CANCELLATION ---")
    display_report()


# ---------------- 14. MAIN MENU ---------------- #
def main_menu():
    choice = ""

    while choice != "8":
        print()
        print("========================================================")
        print("  EXAMINATION HALL ALLOCATION SYSTEM (PROJECT 16)")
        print("========================================================")
        print("1. Reset / Load Default Demo Data (65 Students, 3 Rooms)")
        print("2. Add Student Manually")
        print("3. Add Room Manually")
        print("4. Run Seat Allocation")
        print("5. Show Full Allocation Report (Seating Charts)")
        print("6. Mark Student Absent & Fill from Waiting List")
        print("7. Cancel a Room & Redistribute Students")
        print("8. Exit")
        print("========================================================")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            reset_to_default()
        elif choice == "2":
            add_student()
        elif choice == "3":
            add_room()
        elif choice == "4":
            allocate_seats()
        elif choice == "5":
            display_report()
        elif choice == "6":
            mark_absent()
        elif choice == "7":
            cancel_room()
        elif choice == "8":
            print("Exiting Examination Hall Allocation System. Goodbye!")
        else:
            print("Invalid choice! Please enter 1 to 8.")


# Start the program
main_menu()
