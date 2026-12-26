
# ==========================================
# DAY 02: PYTHON OPERATORS AND STRINGS
# ==========================================

# 1. ARITHMETIC OPERATORS

a = 10
b = 3

print("=== ARITHMETIC OPERATORS ===")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Remainder:", a % b)
print("Power:", a ** b)


# 2. COMPARISON OPERATORS

print("\n=== COMPARISON OPERATORS ===")

x = 10
y = 20

print("Equal:", x == y)
print("Not Equal:", x != y)
print("Greater:", x > y)
print("Less:", x < y)
print("Greater or Equal:", x >= y)
print("Less or Equal:", x <= y)


# 3. ASSIGNMENT OPERATORS

print("\n=== ASSIGNMENT OPERATORS ===")

number = 10

number += 5
print("After += 5:", number)

number -= 3
print("After -= 3:", number)

number *= 2
print("After *= 2:", number)


# 4. LOGICAL OPERATORS

print("\n=== LOGICAL OPERATORS ===")

age = 25
has_license = True

print("AND:", age >= 18 and has_license)
print("OR:", age < 18 or has_license)
print("NOT:", not has_license)


# 5. STRING BASICS

print("\n=== STRING BASICS ===")

first_name = "John"
last_name = "Smith"

full_name = first_name + " " + last_name

print("Full Name:", full_name)
print("Repeated Text:", "Python " * 3)


# 6. STRING INDEXING

print("\n=== STRING INDEXING ===")

language = "Python"

print("First Character:", language[0])
print("Second Character:", language[1])
print("Last Character:", language[-1])


# 7. STRING SLICING

print("\n=== STRING SLICING ===")

print("First 2:", language[0:2])
print("First 4:", language[:4])
print("From Index 2:", language[2:])
print("Reverse:", language[::-1])


# 8. STRING METHODS

print("\n=== STRING METHODS ===")

text = "  hello python  "

print("Upper:", text.upper())
print("Lower:", text.lower())
print("Title:", text.title())
print("Strip:", text.strip())
print("Replace:", text.replace("python", "world"))

message = "I am learning Python"

print("Starts With I:", message.startswith("I"))
print("Find learning:", message.find("learning"))
print("Split:", message.split())


# 9. F-STRINGS

print("\n=== F-STRINGS ===")

name = "Alex"
age = 25
profession = "AI/ML Engineer"

print(f"My name is {name}.")
print(f"I am {age} years old.")
print(f"My goal is to become an {profession}.")

# END OF DAY 02
