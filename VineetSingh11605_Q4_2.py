# Name: Vineet Singh | Roll No: 11605 | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
path = lambda name: os.path.join(BASE, name)

# ---------- Create sample CSV ----------
records = [
    (1, "Aarav", "CSE", 88, "Pass"), (2, "Diya", "ECE", 72, "Pass"),
    (3, "Kabir", "CSE", 45, "Fail"), (4, "Isha", "MECH", 91, "Pass"),
    (5, "Rohan", "ECE", 58, "Fail"), (6, "Saanvi", "CSE", 67, "Pass"),
    (7, "Vivaan", "MECH", 39, "Fail"), (8, "Anaya", "ECE", 80, "Pass"),
    (9, "Arjun", "MECH", 74, "Pass"), (10, "Myra", "CSE", 95, "Pass"),
    (11, "Reyansh", "ECE", 62, "Pass"), (12, "Tara", "MECH", 55, "Fail"),
]
with open(path("students.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(records)

# ---------- Extract ----------
with open(path("students.csv"), newline="") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])

# ---------- Transform: statistics ----------
scores = [r["Score"] for r in rows]
groups = defaultdict(list)
for r in rows:
    groups[r["Branch"]].append(r["Score"])

stats = {
    "overall": {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
                "min": min(scores), "max": max(scores)},
    "by_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)} for b, v in groups.items()},
}
THRESHOLD = 60
filtered = [r for r in rows if r["Score"] >= THRESHOLD]
print("Statistics:", json.dumps(stats, indent=2))
print(f"Records with Score >= {THRESHOLD}: {len(filtered)}")

# ---------- Load: JSON ----------
with open(path("students.json"), "w") as f:
    json.dump({"summary": stats, "records": filtered}, f, indent=4)

# ---------- Load: XML ----------
root = ET.Element("students", threshold=str(THRESHOLD))
for r in filtered:
    s = ET.SubElement(root, "student", id=str(r["ID"]))
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, key.lower()).text = str(r[key])
ET.indent(ET.ElementTree(root))
ET.ElementTree(root).write(path("students.xml"), encoding="utf-8", xml_declaration=True)

# ---------- Load: styled HTML ----------
html = ["<html><head><title>Student Report</title><style>",
        "body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:60%}",
        "th,td{border:1px solid #888;padding:8px;text-align:center}",
        "th{background:#2c3e50;color:white}tr:nth-child(even){background:#f2f2f2}",
        "</style></head><body>", f"<h2>Students with Score &ge; {THRESHOLD}</h2>",
        "<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
for r in filtered:
    html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                f"<td>{r['Score']:.0f}</td><td>{r['Status']}</td></tr>")
html.append("</table></body></html>")
with open(path("students.html"), "w") as f:
    f.write("\n".join(html))
print("Created: students.csv, students.json, students.xml, students.html")
