def class_average(students, passing=40):
    total = 0
    passed = 0

    for s in students:
        # Bug 1: += accumulates marks instead of overwriting total.
        total += s["marks"]

        # Bug 2: >= includes students scoring exactly 40.
        if s["marks"] >= passing:
            passed += 1

    # Bug 3: Average now uses the accumulated total.
    average = total / len(students)
    pass_rate = passed / len(students) * 100

    return average, pass_rate


data = [
    {"name": "asha", "marks": 88},
    {"name": "ravi", "marks": 92},
    {"name": "meera", "marks": 79},
    {"name": "dev", "marks": 40},
]

avg, rate = class_average(data)

print(f"average: {avg}")
print(f"pass rate: {rate}%")
