s = input("Enter a string: ")

freq = {}

for i in s:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print("Character frequency:", freq)
