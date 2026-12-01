import csv

data = {'Name': 'Anu', 'Age': 20, 'Course': 'MCA'}

f = open("student.csv", "w", newline="")

writer = csv.writer(f)
writer.writerow(data.keys())
writer.writerow(data.values())

f.close()

f = open("student.csv", "r")

reader = csv.reader(f)

for row in reader:
    print(row)

f.close()
