h = int(input("Введіть висоту жердини (h): "))
a = int(input("Введіть денний підйом равлика (a): "))
b = int(input("Введіть нічне сповзання равлика (b): "))

# height remaining before the final day's climb
x = h - a  

# Calculate the number of days needed to reach the top
days = (x + (a - b) - 1) // (a - b) + 1

# Output result with explanation
print("Равлик доповзе до вершини на день:", days)