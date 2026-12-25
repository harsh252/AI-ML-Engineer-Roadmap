
# ============================================================
# DAY 1: PYTHON FUNDAMENTALS
# Phase 1 - Week 1
# ============================================================

# PROGRAM 1: Print your name, age and profession

print("\n--- Program 1: Personal Information ---")

name = "Your Name"
age = 25
profession = "Aspiring AI/ML Engineer"

print("Name:", name)
print("Age:", age)
print("Profession:", profession)


# PROGRAM 2: Add two numbers

print("\n--- Program 2: Add Two Numbers ---")

num1 = 10
num2 = 20

total = num1 + num2

print("First number:", num1)
print("Second number:", num2)
print("Sum:", total)


# PROGRAM 3: Calculate the area of a rectangle

print("\n--- Program 3: Rectangle Area ---")

length = 10
width = 5

area = length * width

print("Length:", length)
print("Width:", width)
print("Area:", area)


# PROGRAM 4: Convert Celsius to Fahrenheit
# Formula: Fahrenheit = (Celsius * 9/5) + 32

print("\n--- Program 4: Celsius to Fahrenheit ---")

celsius = 30

fahrenheit = (celsius * 9 / 5) + 32

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)


# PROGRAM 5: Calculate simple interest
# Formula: SI = (Principal * Rate * Time) / 100

print("\n--- Program 5: Simple Interest ---")

principal = 10000
rate = 5
time = 2

simple_interest = (principal * rate * time) / 100

print("Principal:", principal)
print("Rate:", rate)
print("Time:", time)
print("Simple Interest:", simple_interest)


# PROGRAM 6: Swap two variables

print("\n--- Program 6: Swap Two Variables ---")

a = 10
b = 20

print("Before swapping: a =", a, "b =", b)

a, b = b, a

print("After swapping: a =", a, "b =", b)


# PROGRAM 7: Convert minutes into hours and minutes

print("\n--- Program 7: Minutes Conversion ---")

total_minutes = 150

hours = total_minutes // 60
remaining_minutes = total_minutes % 60

print("Total minutes:", total_minutes)
print("Hours:", hours)
print("Remaining minutes:", remaining_minutes)


# PROGRAM 8: Calculate the average of five numbers

print("\n--- Program 8: Average of Five Numbers ---")

n1 = 80
n2 = 90
n3 = 70
n4 = 85
n5 = 95

average = (n1 + n2 + n3 + n4 + n5) / 5

print("Average:", average)


# PROGRAM 9: Calculate percentage of marks

print("\n--- Program 9: Marks Percentage ---")

obtained_marks = 420
total_marks = 500

percentage = (obtained_marks / total_marks) * 100

print("Obtained marks:", obtained_marks)
print("Total marks:", total_marks)
print("Percentage:", percentage, "%")


# PROGRAM 10: Check the type of different variables

print("\n--- Program 10: Variable Types ---")

student_name = "Amit"
student_age = 22
student_percentage = 87.5
is_passed = True
result = None

print(student_name, "->", type(student_name))
print(student_age, "->", type(student_age))
print(student_percentage, "->", type(student_percentage))
print(is_passed, "->", type(is_passed))
print(result, "->", type(result))


# ============================================================
# BONUS: Take input from the user
# ============================================================

print("\n--- Bonus: User Input ---")

user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))

print(f"Hello {user_name}! You are {user_age} years old.")
