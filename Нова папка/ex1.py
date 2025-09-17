# Read three integers from input
a = int(input())
b = int(input())
c = int(input())

# Calculate sum of the three numbers
sum_ = a + b + c

# Calculate product of the three numbers
product = a * b * c

# Calculate a raised to the power of (b - c)
power = a ** (b - c)

# Print results
print("Сума:", sum_)
print("Добуток:", product)
print("Результат піднесення першого числа до степеня різниці другого і третього чисел:", power)