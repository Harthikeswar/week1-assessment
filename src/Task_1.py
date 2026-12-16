def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    cap = options.get("cap")
    if cap is not None and result > cap:
        result = cap
    return result

class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name} earns {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, manages {self.team_size} people"

employees = [
    {"name": "Arun", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "salary": 60000, "city": "Bangalore"},    
    {"name": "Divya", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "salary": 48000, "city": "Mumbai"},
]

# Comprehension, map/lambda, filter
print("Above 50000:", [e["name"] for e in employees if e["salary"] > 50000])
raised = list(map(lambda e: {**e, "salary": e["salary"] * 1.1}, employees))
chennai = list(filter(lambda e: e["city"] == "Chennai", employees))
print("Chennai:", [e["name"] for e in chennai])

# continue / break
for s in [30000, 0, 60000, 90000, 75000]:
    if s == 0:
        continue          # skip salary 0
    if s > 85000:
        print("Stopping at", s)
        break             # stop after first salary above 85000

# Custom exception with try/except/finally
try:
    Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error:", e)
finally:
    print("Transaction finished")

# Quick demos
print(bonus(50000, 0.1, 500, 200, cap=5500))   # 5500
print(Manager("Asha", 80000, 5).get_details())