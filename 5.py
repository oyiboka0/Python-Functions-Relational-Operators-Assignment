# Question 5
# A cold-chain logistics tracker verifies whether a refrigerated truck's compartment temperature remains strictly below 8 degrees and strictly above 2 degrees during transit. Write a Python function that accepts the compartment temperature reading, evaluates both relational bounds, and returns both boolean outcomes for display.


#                         Solution:


def check_temperature(temperature):
    below_upper_limit = temperature < 8
    above_lower_limit = temperature > 2

    return below_upper_limit, above_lower_limit


# Test temperature reading
currentTemperature = 5.5

# Receive both returned Boolean values
upperCheck, lowerCheck = check_temperature(currentTemperature)

# Display results
print("Temperature Below 8 Degrees:", upperCheck)
print("Temperature Above 2 Degrees:", lowerCheck)
