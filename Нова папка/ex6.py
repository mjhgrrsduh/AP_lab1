# Read input numbers
n1 = int(input("Введіть число №1: "))
n2 = int(input("Введіть число №2: "))
n3 = int(input("Введіть число №3: "))

# Get last digit of each number
d1 = n1 % 10
d2 = n2 % 10
d3 = n3 % 10

# Output last digits
print(f"Остання цифра числа №1: {d1}")
print(f"Остання цифра числа №2: {d2}")
print(f"Остання цифра числа №3: {d3}")