# Name: Vineet Singh | Roll No: 11605 | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<12}{self.department:<12}"
                f"{type(self).__name__:<18}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)

    def display_info(self):
        return super().display_info() + f"(attendance {self.attendance_pct}%)"


staff = [
    FullTimeEmployee(101, "Anita", "CSE", 50000, 20, 10, 5000),
    FullTimeEmployee(102, "Rahul", "Maths", 45000, 20, 10, 3000),
    PartTimeEmployee(201, "Meera", "Physics", 500, 80),
    PartTimeEmployee(202, "Karan", "CSE", 600, 60),
    Intern(301, "Sneha", "CSE", 12000, 90),
    Intern(302, "Vikram", "Library", 10000, 75),
]

print("=" * 84)
print(f"{'MONTHLY PAYROLL REPORT':^84}")
print("=" * 84)
print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<18}{'Salary':>36}")
print("-" * 84)
total = 0
for emp in staff:                       # polymorphic call
    salary = emp.calculate_salary()
    total += salary
    print(f"{emp.display_info():<66}{salary:>18,.2f}")
print("-" * 84)
print(f"{'TOTAL EXPENDITURE':<66}{total:>18,.2f}")
