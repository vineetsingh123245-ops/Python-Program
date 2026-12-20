# Name: Vineet Singh | Roll No: 11605 | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

# ---------- 1. Generate sample log (write mode) ----------
random.seed(7)
messages = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retry attempt made"],
    "ERROR": ["Database connection failed", "Request timeout", "Null pointer exception"],
}
start = datetime(2026, 1, 15, 9, 0, 0)
with open(LOG, "w") as f:
    for i in range(25):
        level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {level} {random.choice(messages[level])}\n")

# ---------- 2. Parse (read mode) ----------
lines = words = chars = 0
levels = Counter()
word_counter = Counter()
with open(LOG, "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        words += len(line.split())
        parts = line.split(maxsplit=3)
        levels[parts[2]] += 1
        word_counter.update(re.findall(r"[a-z]+", parts[3].lower()))

top5 = word_counter.most_common(5)

# ---------- 3. Report (write mode) ----------
with open(REPORT, "w") as f:
    f.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
    f.write(f"Total lines      : {lines}\n")
    f.write(f"Total words      : {words}\n")
    f.write(f"Total characters : {chars}\n\nSeverity counts\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        f.write(f"  {lvl:<8}: {levels[lvl]}\n")
    f.write("\nTop 5 frequent words (message text)\n")
    for w, c in top5:
        f.write(f"  {w:<12}{c}\n")

# ---------- 4. Audit (append mode) ----------
with open(AUDIT, "a") as f:
    f.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print(open(REPORT).read())
print("Files created: server.log, report.txt, audit.txt")
