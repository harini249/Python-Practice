class Employee:
    company = "ABC Technologies"

    @classmethod
    def change_company(cls):
        cls.company = "AI Technologies"

Employee.change_company()
print(Employee.company)
