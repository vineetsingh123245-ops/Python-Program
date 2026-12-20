# Name: Vineet Singh | Roll No: 11605 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")           # remove this line if you want plt.show() windows
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 24
df = pd.DataFrame(rng.integers(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (5 * 100) * 100


def grade(p):
    if p >= 80: return "A"
    if p >= 70: return "B"
    if p >= 60: return "C"
    if p >= 50: return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
print(df.head(), "\n\nSubject averages:\n", averages, "\n\nGrades:\n", grade_counts)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = plt.cm.viridis(np.linspace(0.2, 0.85, len(subjects)))
bars = ax.bar(subjects, averages, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject"); ax.set_ylabel("Average Marks"); ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5); ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (b) Pie chart (explode top slice)
fig, ax = plt.subplots(figsize=(6, 6))
explode = [0.1 if c == grade_counts.max() else 0 for c in grade_counts]
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
       shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="best")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="steelblue", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label="Mean")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage"); ax.set_ylabel("Number of Students")
ax.grid(alpha=0.4); ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight"); plt.close(fig)
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
