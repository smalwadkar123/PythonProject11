# Ex3---> Static and non-static method in same class

class demo3:

    def m1(self):

        print("running non static method")

    @staticmethod
    def m2():

        print("running static method")
# To call non-static method
d3=demo3()

d3.m1()

# To call static method
demo3.m2()