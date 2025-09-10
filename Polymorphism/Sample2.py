# Method overiding:

# Ex2: method overriding with super()

class A:
    def m1(self):
        print("running method m1 from parent class")

class B(A):
    def m1(self):
        super().m1()
        print("running method m2 from sub class")

b=B()
b.m1()


