# Question 2
# A payroll processing service needs a reusable module to compute weekly overtime earnings for factory staff. Write a documented Python function that accepts an employee's regular hours worked and hourly pay rate, calculates the total base pay, returns the computed amount to the caller, and prints the returned payout for two different employees.

#                         Solution:     

def calculate_pay(hours_worked, hourly_rate):
    total_pay = hours_worked * hourly_rate
    return total_pay


# Calculate payout for two employees
employeeOne = calculate_pay(40, 2500)
employeeTwo = calculate_pay(35, 3000)

# Print returned payouts
print("Employee One Weekly Pay: ₦", employeeOne)
print("Employee Two Weekly Pay: ₦", employeeTwo)
