# Name: Vineet Singh | ERP ID: 11605 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor
import re

text = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")
email = input("Enter an email (for masking): ")
phone = input("Enter a phone number (for masking): ")

# ---------- Text report ----------
words = [w.strip(".,!?;:\"'()[]").lower() for w in text.split()]
words = [w for w in words if w]
sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

upper = lower = digits = special = spaces = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

palindromes = sorted({w for w in words if len(w) > 1 and w == w[::-1]})
reversed_words = " ".join(w[::-1] for w in words)

print("\n========== TEXT REPORT ==========")
print("Word count        :", len(words))
print("Sentence count    :", len(sentences))
print(f"Uppercase: {upper} | Lowercase: {lower} | Digits: {digits} | "
      f"Special: {special} | Spaces: {spaces}")
print("Palindrome words  :", palindromes if palindromes else "None")
print("Reversed words    :", reversed_words)

# ---------- Masking using slicing ----------
local, _, domain = email.partition("@")
masked_email = local[:1] + "*" * max(len(local) - 2, 0) + local[-1:] + "@" + domain
masked_phone = "*" * (len(phone) - 4) + phone[-4:]
print("Masked email      :", masked_email)
print("Masked phone      :", masked_phone)

# ---------- Password audit ----------
rules = {
    "Length >= 10": len(password) >= 10,
    "Has upper & lower case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Has a digit": any(c.isdigit() for c in password),
    "Has a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": " " not in password,
}
score = sum(rules.values())
print("\n========== PASSWORD AUDIT ==========")
for rule, ok in rules.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {rule}")
if score <= 2:
    level = "Weak"
elif score <= 4:
    level = "Medium"
else:
    level = "Strong"
print(f"Strength score: {score}/5 ({level})")
