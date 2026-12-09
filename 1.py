# Question 1
# A warehouse quality-assurance system monitors storage room temperatures against strict safety boundaries. Write a Python script that accepts a current sensor reading and checks whether the temperature is strictly greater than 15 degrees, strictly less than 30 degrees, greater than or equal to 20 degrees, and less than or equal to 25 degrees, outputting each boolean evaluation result.


#                         Solution:

temperature = float(input("Enter the current temperature reading: "))

result1 = temperature > 15
result2 = temperature < 30
result3 = temperature >= 20
result4 = temperature <= 25

print(f"Temperature is strictly greater than 15: {result1}")
print(f"Temperature is strictly less than 30: {result2}")
print(f"Temperature is greater than or equal to 20: {result3}")
print(f"Temperature is less than or equal to 25: {result4}")