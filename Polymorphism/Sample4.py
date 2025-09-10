# Method Overloading:-

# Declaring multiple method with same name but different arguments/parameters/inputs in a same class is called Method overloading

# Ex1:-

class Demo:
    def add(self, a=0, b=0, c=0, d=0):
        print(a+b+c+d)

d=Demo()
d.add()
d.add(a=10,b=20)
d.add(a=20,b=30,c=40)
d.add(a=20,b=90,c=30,d=40)

# Ex2:-

class sample:
    def printName(self,sName="Mahesh"):
        print(sName)

s=sample()
s.printName()
s.printName("Sourabh")