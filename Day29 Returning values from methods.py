# RETURN VALUES FROM METHODS

# Ex 1

class Calculator:
    def add(self):
        return 20 + 30
    def multiply(self):
        return self.add() * 2
a = Calculator()
print(a.multiply())
