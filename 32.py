# Practical 32: Constructor and destructor usage
class Demo:
    def __init__(self, name):
        self.name = name
        print("Constructor called for", self.name)
    def __del__(self):
        print("Destructor called for", self.name)
obj = Demo("Python")
print("Object name:", obj.name)
del obj
