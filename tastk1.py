# This program calculates the factorial of a given number using a for loop.

# Define a function to calculate the factorial of a number
def factorial(n):
    counter = 1  # Initialize counter to 1
    for i in range(1, n + 1):  # Loop from 1 to n (inclusive)
        counter *= i  # Multiply counter by current number
    return counter  # Return the computed factorial

# Prompt the user to enter a number
n = int(input("Enter a number: "))

# Call the factorial function and store the result
result = factorial(n)

# Print the factorial result
print(f"The factorial is: {result}")
