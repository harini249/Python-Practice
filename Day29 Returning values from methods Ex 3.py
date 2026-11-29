# RETURN VALUES FROM METHODS

# Ex 3

class Employee:
    company = "ABC Technology"
    def __init__(self,name,role,salary):
        self.name = name
        self.role = role
        self.salary = salary

e1 = Employee("Harini", "Python Developer", 25000)
e2 = Employee("Anu", "Data Analyst", 30000)
e1.salary = 28000
Employee.company = "XYZ Technology"
print("Employee 1 :")
print(e1.name)
print(e1.role)
print(e1.salary)
print(e1.company)

print("Employee 2 :")
print(e2.name)
print(e2.role)
print(e2.salary)
print(e2.company)
