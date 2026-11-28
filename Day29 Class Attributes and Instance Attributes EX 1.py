# Class Attributes and Instance Attributes

class Student:
    school = "ABC School"
    def __init__(self,name,age,course):
        self.name = name
        self.age = age
        self.course = course

s1 = Student("Harini", 22, "Python")
s2 = Student("Anu", 21, "SQL")
s1.course =  "Python Full Stack"
Student.school = "XYZ School"
print("Student 1:")
print(s1.name)
print(s1.age)
print(s1.course)
print(s1.school)

print("\nStudent 2:")
print(s2.name)
print(s2.age)
print(s2.course)
print(s2.school)
