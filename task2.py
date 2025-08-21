import math  # Import the math module for mathematical functions

# Ask the user to enter a number and convert the input to float
number = float(input("Enter a number: "))

# Calculate the square root of the number
sqrt_value = math.sqrt(number)

# Calculate the natural logarithm (base e) of the number
log_value = math.log(number)

# Calculate the sine of the number (in radians)
sine_value = math.sin(number)

# Print the results
print(f"Square root {number}: {sqrt_value}")
print(f"Logarithm {number}: {log_value}")
print(f"Sine {number} (in radians): {sine_value}")