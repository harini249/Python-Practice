# types of methods in oops : Class method Ex 2 

class Employee:
    company = "ABC Technologies"

    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
Employee.change_company("Python Technologies")

print(Employee.company)


