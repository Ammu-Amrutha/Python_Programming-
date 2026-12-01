word = input("Enter a word: ")

vowels = []

for ch in word:
    if ch.lower() in 'aeiou':
        vowels.append(ch)

print("Vowels:", vowels)
