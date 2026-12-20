# CS393 Group 15 Python Projects

This repository contains the **Python Lab (CS 393)** projects built by **Group 15** (3rd Semester CSE-2, **Dr. B. C. Roy Engineering College, Durgapur**).

Both programs are written in plain **Python 3** and run completely offline without needing any extra downloads or external libraries.

## Group 15 Members

| Sl. No. | Student Name | Roll Number |
| :---: | :--- | :--- |
| 1 | Sarthak Sinha | 120001254114 |
| 2 | Satyam Kumar | 120001254115 |
| 3 | Sayandeep Chanda | 120001254116 |

## Repository Structure

```text
CS393 Group 15 Python Projects/
├── README.md
├── Presentation/
│   └── Group 15 Presentation.pdf
├── Project 15 - File Organizer Script/
│   ├── README.md
│   ├── Project 15 - File Organizer Script.py
│   └── Project 15 - Report.pdf
└── Project 16 - Intelligent Examination Hall Allocation System/
    ├── README.md
    ├── Project 16 - Intelligent Examination Hall Allocation System.py
    └── Project 16 - Report.pdf
```

```mermaid
flowchart TD
    Root["CS393 Group 15 Python Projects"] --> Pres["Presentation/"]
    Root --> P15["Project 15 - File Organizer Script/"]
    Root --> P16["Project 16 - Intelligent Examination Hall Allocation System/"]

    Pres --> Ppt["Group 15 Presentation.pdf"]

    P15 --> P15R["README.md"]
    P15 --> P15Code["Project 15 - File Organizer Script.py"]
    P15 --> P15Rep["Project 15 - Report.pdf"]

    P16 --> P16R["README.md"]
    P16 --> P16Code["Project 16 - Intelligent Examination Hall Allocation System.py"]
    P16 --> P16Rep["Project 16 - Report.pdf"]
```

## Projects Included

| Project | Title | What It Does | Source Code | Guide | Report (PDF) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **15** | **File Organizer Script** | Sorts loose files in any folder into 9 neat categories using important words first, then file types—with a safe preview, automatic numbering for duplicates, and one-click Undo. | [`Project 15 - File Organizer Script.py`](./Project%2015%20-%20File%20Organizer%20Script/Project%2015%20-%20File%20Organizer%20Script.py) (294 lines) | [Project 15 Guide](./Project%2015%20-%20File%20Organizer%20Script/README.md) | [Project 15 Report](./Project%2015%20-%20File%20Organizer%20Script/Project%2015%20-%20Report.pdf) |
| **16** | **Intelligent Examination Hall Allocation System** | Assigns exam desks across multiple halls so side-by-side students never write the same subject, seats priority students in the front row, uses fewer halls, and handles absentees or closed rooms live. | [`Project 16 - Intelligent Examination Hall Allocation System.py`](./Project%2016%20-%20Intelligent%20Examination%20Hall%20Allocation%20System/Project%2016%20-%20Intelligent%20Examination%20Hall%20Allocation%20System.py) (720 lines) | [Project 16 Guide](./Project%2016%20-%20Intelligent%20Examination%20Hall%20Allocation%20System/README.md) | [Project 16 Report](./Project%2016%20-%20Intelligent%20Examination%20Hall%20Allocation%20System/Project%2016%20-%20Report.pdf) |

## How to Run Either Project

You only need **Python 3** installed on your computer. No `pip install` commands are required.

**Run Project 15:**
```bash
cd "Project 15 - File Organizer Script"
python "Project 15 - File Organizer Script.py"
```

**Run Project 16:**
```bash
cd "Project 16 - Intelligent Examination Hall Allocation System"
python "Project 16 - Intelligent Examination Hall Allocation System.py"
```

## Presentation & Reports (View Directly on GitHub)

- **Group 15 Presentation (24 Slides):** [`Presentation/Group 15 Presentation.pdf`](./Presentation/Group%2015%20Presentation.pdf) — Covers both projects, core code, verified live runs, strengths, and future scope.
- **Project 15 Report (11 Pages):** [`Project 15 - File Organizer Script/Project 15 - Report.pdf`](./Project%2015%20-%20File%20Organizer%20Script/Project%2015%20-%20Report.pdf) — Complete CS 393 academic report (Sections 1–11).
- **Project 16 Report (12 Pages):** [`Project 16 - Intelligent Examination Hall Allocation System/Project 16 - Report.pdf`](./Project%2016%20-%20Intelligent%20Examination%20Hall%20Allocation%20System/Project%2016%20-%20Report.pdf) — Complete CS 393 academic report (Sections 1–11).