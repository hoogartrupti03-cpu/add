# This program adds two numbers entered by the user

# Get input from user
num1 = input("Enter the first number: ")
num2 = input("Enter the second number: ")

# Convert inputs to float (or int if you want only integers)
num1 = float(num1)
num2 = float(num2)

# Add the numbers
sum_result = num1 + num2

# Display the result
print("The sum of", num1, "and", num2, "is", sum_result)