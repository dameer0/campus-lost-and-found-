# Campus Lost-and-Found Management System

A menu-driven Python program that keeps campus lost and found reports in one place.
Built as a collaborative project for **Computational Thinking and Programming (2026CSAE100)**, Bennett University.

## Features
- Report a lost or found item, with checks for required fields and the date (YYYY-MM-DD)
- Search open reports by item name, category, description or location
- Suggest possible lost/found matches using a simple rule-based score
- View all records and mark a report as resolved
- Summary of total, lost, found, open and resolved records
- Records saved in `items.csv`, so they are still there next time

## How matching works
Each open lost report is compared with each open found report. A pair gets 2 points for the same category, 2 points for the same location, and up to 3 points for shared words in the item name and description. Pairs scoring 2 or more are listed, highest first. This is a simple rule-based method, not AI, and a match is only a suggestion: ownership must be verified before an item is returned.

## Run it
```
python campus_lost_found.py
```
Requires Python 3. Uses only the standard library (`csv`, `os`, `datetime`).

## Files
- `campus_lost_found.py` – the program
- `items.csv` – sample data
- `flowchart.png` – program flow
- `screenshot1_report.png`, `screenshot2_match.png`, `screenshot3_summary.png` – example outputs

## Team
- Dameer Ulla Khan (S26CSEU0275)
- Priyanshu Ransiwal (S26CSEU0286)
- Devansh Vardhan (S26CSEU0267)
- Atharv (S26CSEU0285)
- Tanisha (S26CSEU0288)
