class A:
    def show(self):
        print("A")
class B(A):
    def show(self):
        print("B")
class C(A):
    def show(self):
        print("C")
class D(B, C):
    pass

obj = D()
obj.show()

print([cls.__name__ for cls in D.__mro__])