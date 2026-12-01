current_year = 2026
final_year = int(input("Enter the final year: "))

print("Future leap years are:")

for year in range(current_year, final_year + 1):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print(year)
