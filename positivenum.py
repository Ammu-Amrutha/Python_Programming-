numbers = list(map(int, input("Enter numbers: ").split()))

positive = []

for i in numbers:
    if i > 0:
        positive.append(i)

print("Positive numbers:", positive)
