# Name: Vineet Singh | ERP ID: 11605 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(j) for j in range(1, i + 1)))


def read_int(prompt):
    """Explicit type casting with validation; returns None if invalid."""
    raw = input(prompt)
    try:
        value = int(raw)
    except ValueError:
        print("  Invalid input: please enter a whole number.")
        return None
    if value <= 0:
        print("  Please enter a positive number.")
        return None
    return value


while True:
    print("\n===== NUMBER SUITE =====")
    print("1. Prime factors & prime check")
    print("2. Armstrong & Palindrome check")
    print("3. GCD / LCM")
    print("4. Numeric pyramid")
    print("5. (Future option)")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    if choice not in {"0", "1", "2", "3", "4", "5"}:
        print("Invalid choice, try again.")
        continue                      # re-prompt

    if choice == "0":
        print("Goodbye!")
        break                         # exit

    elif choice == "1":
        n = read_int("Enter a number: ")
        if n is None:
            continue
        factors = prime_factors(n)
        print(f"Prime factors of {n}: {factors if n > 1 else 'none'}")
        print(f"{n} is {'a prime' if n > 1 and factors == [n] else 'not a prime'} number.")

    elif choice == "2":
        n = read_int("Enter a number: ")
        if n is None:
            continue
        print("Armstrong:", "Yes" if is_armstrong(n) else "No")
        print("Palindrome:", "Yes" if is_palindrome(n) else "No")

    elif choice == "3":
        a = read_int("First number: ")
        b = read_int("Second number: ")
        if a is None or b is None:
            continue
        g = gcd(a, b)
        print(f"GCD = {g}, LCM = {a * b // g}")

    elif choice == "4":
        rows = read_int("Number of rows: ")
        if rows is None:
            continue
        pyramid(rows)

    elif choice == "5":
        pass                          # placeholder for a future option
        print("This option is coming soon.")
