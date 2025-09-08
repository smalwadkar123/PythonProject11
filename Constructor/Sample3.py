from Constructor.Sample2 import demo2

print("--------Ex3: Constructor with parameter--------")

class Demo1:

    def __init__(self,name,rollno,Grade):
        print("Running constructor with parameter body",name,rollno,Grade)

        self.name1=name
        self.rollno1=rollno
        self.Grade1=Grade


    def m1(self):
        print("running m1 method")
        print(self.name1)

d1=Demo1("Mohit", 20,'A')
d1.m1()