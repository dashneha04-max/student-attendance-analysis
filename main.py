import pandas as pd
import matplotlib.pyplot as plt

# Read attendance dataset
df = pd.read_csv("attendance.csv")

# Calculate total attendance days
df["Total Days"] = df["Present"] + df["Absent"]

# Calculate attendance percentage
df["Attendance Percentage"] = (
    df["Present"] / df["Total Days"] * 100
).round(2)

# Display student records
print("\nSTUDENT ATTENDANCE REPORT")
print(df.to_string(index=False))

# Calculate class average
average = df["Attendance Percentage"].mean()

print("\nClass Average:", round(average, 2), "%")

# Find students below 75%
low_attendance = df[
    df["Attendance Percentage"] < 75
]

print("\nStudents Below 75% Attendance:")
print(low_attendance[["Name", "Attendance Percentage"]])

# Find highest attendance
topper = df.loc[
    df["Attendance Percentage"].idxmax()
]

print("\nHighest Attendance Student:", topper["Name"])

# Create attendance chart
plt.figure(figsize=(9, 5))

plt.bar(
    df["Name"],
    df["Attendance Percentage"]
)

plt.axhline(
    y=75,
    linestyle="--",
    label="75% Reference"
)

plt.title("Student Attendance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Attendance Percentage")
plt.legend()

plt.tight_layout()

plt.savefig("attendance_chart.png")
plt.show()

# Export attendance report
df.to_csv("attendance_report.csv", index=False)

print("\nReport Generated Successfully!")
