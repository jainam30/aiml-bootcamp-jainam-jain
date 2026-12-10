class Student:
    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        self.marks = []
        
    def add_mark(self, score):
        self.marks.append(score)
        
    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)
        
    def highest(self):
        if not self.marks:
            return 0
        return max(self.marks)
        
    def lowest(self):
        if not self.marks:
            return 0
        return min(self.marks)
        
student1 = Student("Rahul", 1)
student2 = Student("Priya", 2)
student3 = Student("John", 3)

student1.add_mark(80)
student1.add_mark(70)
student1.add_mark(90)

student2.add_mark(75)
student2.add_mark(55)
student2.add_mark(85)

student3.add_mark(25)
student3.add_mark(35)
student3.add_mark(45)

print("Name:", student1.name)
print("Average:", student1.average())
print("Highest:", student1.highest())
print("Lowest:", student1.lowest())

print("Name:", student2.name)
print("Average:", student2.average())
print("Highest:", student2.highest())
print("Lowest:", student2.lowest())

print("Name:", student3.name)
print("Average:", student3.average())
print("Highest:", student3.highest())
print("Lowest:", student3.lowest())