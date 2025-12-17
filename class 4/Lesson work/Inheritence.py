class Parent:
    x = 10
    y = "xyz"
    def __init__(self):
        print("The constructor of parent class is called: ")
    def f1(self):
        print("f1 from class parent")
    def f2(self):
        print("f2 from class parent")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("constructor of class child in called: ")
    def f3(self):
        print("f3 from class child")

a = Parent()
a.f1()
print(a.y)
print(a.x)

b = Child()
b.f1()
print(b.x)
b.f2()
b.f3()