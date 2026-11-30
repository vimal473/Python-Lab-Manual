# Practical 34: Instance, class and static methods
class Calculator:
    def __init__(self, value):
        self.value = value
    def show(self):
        print("Instance method:", self.value)
    @classmethod
    def description(cls):
        print("Class method:", cls.__name__)
    @staticmethod
    def add(a, b):
        return a + b
c = Calculator(10)
c.show()
Calculator.description()
print("Static method:", Calculator.add(5, 7))
