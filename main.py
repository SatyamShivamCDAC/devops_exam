import csv

with open('tips.csv', mode='r') as file:
    reader = csv.reader(file)
    for row_num, row in enumerate(reader, 1):
        print(f"{row}")

