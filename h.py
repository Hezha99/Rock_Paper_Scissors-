
# Employee Salary Analyzer

employee_count = int(input("Enter the number of employees: "))

male_count = 0
female_count = 0

male_salary_total = 0
female_salary_total = 0

for i in range(employee_count):
    print(f"\n--- Employee {i + 1} ---")

    employee_id = input("Employee ID: ")
    employment_year = int(input("Employment year: "))
    gender = int(input("Gender (1 = Male, 0 = Female): "))
    salary = float(input("Salary: "))

    if gender == 1:
        male_count += 1
        male_salary_total += salary
    else:
        female_count += 1
        female_salary_total += salary

print("\n========== Employee Report ==========")

print(f"Male employees: {male_count}")
print(f"Female employees: {female_count}")

if male_count > 0:
    male_average = male_salary_total / male_count
    print(f"Average male salary: {male_average:.2f}")

if female_count > 0:
    female_average = female_salary_total / female_count
    print(f"Average female salary: {female_average:.2f}")
