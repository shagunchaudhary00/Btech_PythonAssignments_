import pandas as pd

# Read number of records
n = int(input())
records = []

for _ in range(n):
    name, marks, attendance = input().split()
    records.append({
        "Name": name,
        "Marks": int(marks),
        "Attendance": int(attendance)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Filter eligible students (Marks >= 60 and Attendance >= 75)
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

if eligible.empty:
    print("No Eligible Students")
else:
    # Sort by Marks descending, then Name alphabetically ascending
    eligible = eligible.sort_values(
        by=["Marks", "Name"], 
        ascending=[False, True]
    )
    print(eligible.to_string(index=False))
    print("Total eligible count:", len(eligible))