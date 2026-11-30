# Practical 33: Instance variables and class variables
class Student:
    college = "Marwadi University"
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
s1 = Student("Dev", 101)
s2 = Student("Rahul", 102)
print(s1.name, s1.roll_no, s1.college)
print(s2.name, s2.roll_no, s2.college)
