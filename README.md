# BOM Quote & Project Tracker

A Python script that reads a component Bill of Materials (BOM) and task schedule from CSV files, calculates project cost and margin-based quote pricing, finds the longest supplier lead time, and flags delayed milestones.

## Files
- `bom.csv` - component list with unit price, quantity, vendor, and lead time
- `tasks.csv` - project milestones with owners, due dates, and current status
- `tracker.py` - main script that calculates costs, checks deadlines, and exports `summary_report.txt`

## How to run
```bash
python tracker.py