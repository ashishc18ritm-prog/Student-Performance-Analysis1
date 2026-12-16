"""
Student Performance Data Analysis
Run: python analyze.py
Install: pip install -r requirements.txt
All included student records are fictional sample data for learning.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "student_scores.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
subjects = ["math", "science", "english", "computer", "social_science"]

# Calculate each student's average and percentage (each subject is out of 100).
df["average"] = df[subjects].mean(axis=1).round(2)
df["percentage"] = df["average"]
df["result"] = df["percentage"].apply(lambda x: "Pass" if x >= 40 else "Needs Support")

# Summary tables
subject_summary = df[subjects].mean().round(2).rename("average_score").reset_index()
subject_summary.columns = ["subject", "average_score"]
subject_summary.to_csv(OUT / "subject_summary.csv", index=False)

df.sort_values("percentage", ascending=False).to_csv(OUT / "student_analysis.csv", index=False)

overall_average = df["percentage"].mean()
top_student = df.loc[df["percentage"].idxmax()]
needs_support = int((df["result"] == "Needs Support").sum())

# Chart 1: average score by subject
plt.figure(figsize=(9, 5))
plt.bar(subject_summary["subject"].str.replace("_", " ").str.title(), subject_summary["average_score"])
plt.title("Average Score by Subject")
plt.ylabel("Average score (out of 100)")
plt.ylim(0, 100)
plt.xticks(rotation=20, ha="right")
plt.tight_layout()
plt.savefig(OUT / "subject_averages.png", dpi=160)
plt.close()

# Chart 2: distribution of student percentages
plt.figure(figsize=(8, 5))
plt.hist(df["percentage"], bins=8, edgecolor="black")
plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.tight_layout()
plt.savefig(OUT / "percentage_distribution.png", dpi=160)
plt.close()

# Text report
report = f"""STUDENT PERFORMANCE ANALYSIS — SUMMARY

Dataset: {len(df)} fictional student records
Overall class average: {overall_average:.2f}%
Highest average: {top_student['student_name']} ({top_student['percentage']:.2f}%)
Students needing support (below 40%): {needs_support}

Average score by subject:
{subject_summary.to_string(index=False)}

Note: This is a beginner learning project using fictional sample data.
The pass threshold is set to 40% for demonstration and can be changed.
"""
(OUT / "summary_report.txt").write_text(report, encoding="utf-8")
print(report)
print(f"Files saved in: {OUT}")
