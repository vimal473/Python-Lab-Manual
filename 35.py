# Practical 35: Single, multilevel and multiple inheritance
class A:
    def show_a(self):
        print("Class A")
class B(A):
    def show_b(self):
        print("Class B")
class C(B):
    def show_c(self):
        print("Class C")
class X:
    def show_x(self):
        print("Class X")
class Y(A, X):
    pass
obj = C()
obj.show_a()
obj.show_b()
obj.show_c()
obj2 = Y()
obj2.show_a()
obj2.show_x()
