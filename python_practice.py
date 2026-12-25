# Q1. Swap two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
a, b = b, a
print("After swap:", a, b)

# Q2. Area of a rectangle
length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area:", length * width)

# Q3. Simple interest
p = float(input("Enter principal: "))
r = float(input("Enter rate: "))
t = float(input("Enter time in years: "))
print("Simple Interest:", p * r * t / 100)

# Q4. Celsius to Fahrenheit
c = float(input("Enter temperature in Celsius: "))
print("Fahrenheit:", c * 9 / 5 + 32)

# Q5. Average of five subjects
total = 0
for i in range(1, 6):
    total += float(input(f"Enter marks of subject {i}: "))
print("Average:", total / 5)

# Q6. Even or odd
n = int(input("Enter a number: "))
print("Even" if n % 2 == 0 else "Odd")


# ============ CONDITIONAL STATEMENTS ============

# Q1. Greatest among three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
if a >= b and a >= c:
    print("Greatest:", a)
elif b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)

# Q2. Leap year
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap year")
else:
    print("Not a leap year")

# Q3. Positive, negative or zero
n = int(input("Enter a number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

# Q4. Grading system
marks = float(input("Enter marks (0-100): "))
if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
    print("Grade A+")
elif marks >= 75:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")

# Q5. Login validation
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Invalid username or password")

# Q6. Divisible by 5 and 11
n = int(input("Enter a number: "))
if n % 5 == 0 and n % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not divisible by both")


# ============ LEVEL 3: LOOPS AND RANGE ============

# Q1. Numbers from 1 to 100
for i in range(1, 101):
    print(i, end=" ")
print()

# Q2. Even numbers between 1 and 100
for i in range(2, 101, 2):
    print(i, end=" ")
print()

# Q3. Sum of first N natural numbers
n = int(input("Enter N: "))
total = 0
for i in range(1, n + 1):
    total += i
print("Sum:", total)

# Q4. Multiplication table
n = int(input("Enter a number for table: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)

# Q5. Factorial
n = int(input("Enter a number: "))
if n < 0:
    print("Factorial is not defined for negative numbers")
else:
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print("Factorial:", fact)

# Q6. Reverse a number
n = int(input("Enter a number: "))
temp, rev = abs(n), 0
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
print("Reversed:", -rev if n < 0 else rev)

# Q7. Count digits
n = int(input("Enter a number: "))
temp, count = abs(n), 0
while True:
    count += 1
    temp //= 10
    if temp == 0:
        break
print("Digits:", count)

# Q8. Prime number
n = int(input("Enter a number: "))
if n < 2:
    print("Not prime")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print("Not prime")
            break
    else:
        print("Prime")

# Q9. Palindrome number
n = input("Enter a number: ")
print("Palindrome" if n == n[::-1] else "Not a palindrome")

# Q10. Sum of digits
n = abs(int(input("Enter a number: ")))
total = 0
while n > 0:
    total += n % 10
    n //= 10
print("Sum of digits:", total)


# ============ LEVEL 4: PATTERN PROGRAMMING ============
rows = 5

# Q1. Square star pattern
print("\nSquare")
for i in range(rows):
    print("* " * rows)

# Q2. Right triangle
print("\nRight triangle")
for i in range(1, rows + 1):
    print("* " * i)

# Q3. Inverted triangle
print("\nInverted triangle")
for i in range(rows, 0, -1):
    print("* " * i)

# Q4. Number triangle
print("\nNumber triangle")
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# Q5. Pyramid
print("\nPyramid")
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

# Q6. Diamond
print("\nDiamond")
for i in list(range(1, rows + 1)) + list(range(rows - 1, 0, -1)):
    print(" " * (rows - i) + "*" * (2 * i - 1))

# Q7. Floyd's triangle
print("\nFloyd's triangle")
num = 1
for i in range(1, rows + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

# Q8. Alphabet triangle
print("\nAlphabet triangle")
for i in range(1, rows + 1):
    for j in range(i):
        print(chr(65 + j), end=" ")
    print()

# Q9. Hollow square
print("\nHollow square")
for i in range(rows):
    for j in range(rows):
        if i in (0, rows - 1) or j in (0, rows - 1):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Q10. Butterfly
print("\nButterfly")
for i in list(range(1, rows + 1)) + list(range(rows - 1, 0, -1)):
    print("*" * i + " " * (2 * (rows - i)) + "*" * i)