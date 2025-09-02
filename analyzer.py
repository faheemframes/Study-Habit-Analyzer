import json

# Load previous study data
try:
    with open("data.json", "r") as f:
        data = json.load(f)
except:
    data = []

# Add a new study session
subject = input("Enter subject studied: ")
hours = float(input("Enter hours spent: "))
focus_level = input("Enter focus level (High/Medium/Low): ")

session = {
    "subject": subject,
    "hours": hours,
    "focus": focus_level
}
data.append(session)

# Save updated data
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Analyze study habits
summary = {}
for s in data:
    if s["subject"] not in summary:
        summary[s["subject"]] = {"hours": 0, "sessions": 0}
    summary[s["subject"]]["hours"] += s["hours"]
    summary[s["subject"]]["sessions"] += 1

print("\n--- Study Summary ---")
for subj, stats in summary.items():
    avg_hours = stats["hours"] / stats["sessions"]
    print(f"{subj}: Total Hours={stats['hours']}, Avg Hours/Session={avg_hours:.2f}")