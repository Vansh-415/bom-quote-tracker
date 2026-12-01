import csv
from datetime import datetime

# load all parts from bom.csv
def load_bom(file_name):
    parts = []
    with open(file_name, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            price = float(row["unit_price"])
            qty = int(row["qty"])
            days = int(row["lead_days"])

            parts.append({
                "id": row["part_id"],
                "name": row["name"],
                "vendor": row["vendor"],
                "price": price,
                "qty": qty,
                "total": price * qty,
                "days": days
            })
    return parts


# check task deadlines against today's date
def check_tasks(file_name):
    today = datetime.today().date()
    task_list = []

    with open(file_name, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            due = datetime.strptime(row["due_date"], "%Y-%m-%d").date()
            days_left = (due - today).days
            status = row["status"].strip()

            if status.lower() == "done":
                note = "Done"
            elif days_left < 0:
                note = f"DELAYED ({abs(days_left)} days late)"
            elif days_left <= 3:
                note = f"DUE SOON ({days_left} days left)"
            else:
                note = f"On Track ({days_left} days left)"

            task_list.append({
                "id": row["id"],
                "task": row["task"],
                "owner": row["owner"],
                "due": row["due_date"],
                "note": note
            })
    return task_list


parts = load_bom("bom.csv")
tasks = check_tasks("tasks.csv")

# ask user for overhead and margin, or use default 10% and 20%
ov = input("Overhead % (press Enter for 10): ").strip()
mg = input("Profit margin % (press Enter for 20): ").strip()

overhead_pct = float(ov) / 100 if ov else 0.10
margin_pct = float(mg) / 100 if mg else 0.20

parts_cost = 0
slowest = parts[0]

for p in parts:
    parts_cost += p["total"]
    if p["days"] > slowest["days"]:
        slowest = p

overhead_cost = parts_cost * overhead_pct
internal_cost = parts_cost + overhead_cost
final_quote = internal_cost / (1 - margin_pct)
profit = final_quote - internal_cost

lines = []
lines.append("==========================================")
lines.append("      BOM QUOTE & PROJECT STATUS          ")
lines.append("==========================================")
lines.append(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
lines.append("")
lines.append("--- COST SUMMARY ---")
lines.append(f"Hardware BOM Cost : Rs. {parts_cost:,.2f}")
lines.append(f"Overhead ({overhead_pct*100:.0f}%)     : Rs. {overhead_cost:,.2f}")
lines.append(f"Total Cost        : Rs. {internal_cost:,.2f}")
lines.append(f"Final Quote ({margin_pct*100:.0f}% margin): Rs. {final_quote:,.2f}")
lines.append(f"Expected Profit   : Rs. {profit:,.2f}")
lines.append(f"Bottleneck Part   : {slowest['name']} ({slowest['days']} days - {slowest['vendor']})")
lines.append("")
lines.append("--- MILESTONE TRACKER ---")

for t in tasks:
    lines.append(f"{t['id']} | {t['task']} ({t['owner']}) | Due: {t['due']} -> {t['note']}")

output = "\n".join(lines)

print("\n" + output)

with open("summary_report.txt", "w") as out:
    out.write(output + "\n")

print("\nSaved report to summary_report.txt")