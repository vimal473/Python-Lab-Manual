# Practical 37: Method resolution order and magic methods
class A:
    def message(self):
        print("Class A")
class B:
    def message(self):
        print("Class B")
class C(A, B):
    def __str__(self):
        return "Object of class C"
obj = C()
obj.message()
print(obj)
print("MRO:", [cls.__name__ for cls in C.mro()])
