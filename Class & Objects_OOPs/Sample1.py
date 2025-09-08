# Ex1: Instance /non static method

class Demo1:
    def m1(self):          #Zero/Without parameter
        print("running non static method m1")

    def m2(self,num1):            #Method with pqarameter
        print(num1*num1)

    def m3(self):           #Method with no implementation
        pass

# To call instance /non-static method
# Create object of class---->> Demo1()---nothing but classname()----->Call contructor
# use to copy all members of class into object
# call method----> objectname.methodname

d1=Demo1()

d1.m1()
d1.m2(4)
d1.m3()

# Ex2:
class demo2:

    @staticmethod
    def m1():
        print("running static method")

    @staticmethod
    def m2(num1):
        print(num1 * num1)
        print("running static method")


# To call static method
# Classname().methodname

demo2.m1()
demo2.m2(5)

