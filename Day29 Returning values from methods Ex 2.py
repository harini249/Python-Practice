# RETURN VALUES FROM METHODS

#Ex 2

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def get_bonus(self):
        return self.salary*0.10

    def get_total_salary(self):
        return self.get_bonus() + self.salary


a = Employee("Harini",25000)
print("Bonus: ",a.get_bonus())
print("Total Salary:",a.get_total_salary())



