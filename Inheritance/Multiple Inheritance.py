class A():

    def m1(self):
        print("running M1 method")

class B(A):
    def m2(self):
        print("running m2 method")

class C(A):
    def m3(self):
       print("running m3 method")

class D(B,C):
    def m4(self):
       print("running m4 method")

d=D()

d.m4()
d.m1()
d.m3()
d.m2()