# Ex1: Local, class, global variable with non-
# static method

num1=10

class demo1:
    num2=20

    def m1(self):
        num3=30
        print("running static method")
        print(self.num2)
        print(num1)
        print(num3)

    def m2(self,num2):
        print(num2*num2)


d1=demo1()

d1.m1()
d1.m2(3)
print(demo1.num2)
print(d1.num2)


