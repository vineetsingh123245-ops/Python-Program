# Name: Vineet Singh | ERP ID: 11605 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b
def power(a, b): return math.pow(a, b)


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(a)


def log(a): return math.log10(a)
def sin(a): return math.sin(math.radians(a))
def cos(a): return math.cos(math.radians(a))
def tan(a): return math.tan(math.radians(a))


BINARY = {"1": ("Add", add), "2": ("Subtract", sub), "3": ("Multiply", mul),
          "4": ("Divide", div), "5": ("Power", power)}
UNARY = {"6": ("Square root", sqrt), "7": ("Log10", log), "8": ("Sin (deg)", sin),
         "9": ("Cos (deg)", cos), "10": ("Tan (deg)", tan)}

history = []
errors = 0

while True:
    print("\n--- Scientific Calculator ---")
    for k, (n, _) in {**BINARY, **UNARY}.items():
        print(f"{k:>2}. {n}")
    print(" 0. Exit")
    choice = input("Choice: ").strip()
    if choice == "0":
        break
    if choice not in BINARY and choice not in UNARY:
        print("Invalid choice.")
        continue
    try:
        if choice in BINARY:
            name, func = BINARY[choice]
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result = func(a, b)
            expr = f"{name}({a}, {b})"
        else:
            name, func = UNARY[choice]
            a = float(input("Number: "))
            result = func(a)
            expr = f"{name}({a})"
    except ZeroDivisionError:
        errors += 1
        print("Error: division by zero.")
    except NegativeSqrtError as e:
        errors += 1
        print("Error:", e)
    except OverflowError:
        errors += 1
        print("Error: result too large.")
    except ValueError as e:
        errors += 1
        print("Error: invalid input / math domain error ->", e)
    else:
        print(f"Result: {result}")
        history.append({"operation": expr, "result": result})
    finally:
        print(f"[Audit] valid: {len(history)} | errors: {errors}")

print("\n===== HISTORY =====")
for i, h in enumerate(history, 1):
    print(f"{i}. {h['operation']} = {h['result']}")
