
"""
Problem 1.2: Employee Payslip Generator

Calculate employee gross salary, PF deduction and net salary.

Gross Salary = Basic Salary + HRA
PF = Basic Salary * PF Percentage / 100
Net Pay = Gross Salary - PF
"""

# Take employee details from the user
name = input("Enter employee name: ")

basic = float(input("Enter basic salary: "))
hra_pct = float(input("Enter HRA percentage: "))
pf_pct = float(input("Enter PF percentage: "))

# Calculate HRA amount
hra = basic * hra_pct / 100

# Calculate gross salary
gross = basic + hra

# PF is calculated only on basic salary
pf = basic * pf_pct / 100

# Calculate final take-home salary
net_pay = gross - pf

# Display employee payslip
print("\n----- EMPLOYEE PAYSLIP -----")

print(f"Employee : {name}")
print(f"Gross    : {gross:.2f}")
print(f"PF       : {pf:.2f}")
print(f"Net pay  : {net_pay:.2f}")

# End of payslip generation
