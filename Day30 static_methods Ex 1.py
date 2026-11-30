# Static Methods (@staticmethod)

# Ex 1

class Calculator:

    @staticmethod
    def multiply(a,b):
        return a * b

result = Calculator.multiply(2,3)
print(result)
