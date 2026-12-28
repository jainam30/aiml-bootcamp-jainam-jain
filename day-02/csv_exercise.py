import csv
from pathlib import Path

csv_path = Path(__file__).with_name("students.csv")

with csv_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "Marks"])
    writer.writerow(["Rahul", 21, 85])
    writer.writerow(["Priya", 22, 90])
    writer.writerow(["Amit", 20, 78])

with csv_path.open("r", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)
