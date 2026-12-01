list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

if len(list1) == len(list2):
    print("Lists are of same length")
else:
    print("Lists are not of same length")

if sum(list1) == sum(list2):
    print("Sums are equal")
else:
    print("Sums are not equal")

if set(list1) & set(list2):
    print("Common values:", set(list1) & set(list2))
else:
    print("No common values")
