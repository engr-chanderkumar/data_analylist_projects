# Rational operators are used to compare two values. They include:

# Equal to (==)
a = 10

b = 20
print("Is a equal to b?", a == b)  # False
# Not equal to (!=)
a = 10

b = 20
print("Is a not equal to b?", a != b)  # True
# Greater than (>)
a = 10
b = 20
print("Is a greater than b?", a > b)  # False
# Less than (<)
a = 10
b = 20
print("Is a less than b?", a < b)  # True
# Greater than or equal to (>=)

a = 10
b = 20


print("Is a greater than or equal to b?", a >= b)  # False
# Less than or equal to (<=)
a = 10

b = 20
print("Is a less than or equal to b?", a <= b)  # True
# Taking multiple inputs from user and storing them in different variables and printing them.
x,y,z= input("Enter three values: ").split()
print("Value 1: ",x)


print("Value 2:",y)
print("Value 3:",z)
# You can use these operators in conditional statements to control the flow of your program based on comparisons.
# Example:
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")
# Example:
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
if num1 > num2:
    print(f"{num1} is greater than {num2}.")

elif num1 < num2:
    print(f"{num1} is less than {num2}.")

else:
    print(f"{num1} is equal to {num2}.")