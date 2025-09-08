# Example of Local, Global, &Class variable with satic method

num1=10

class demo1:

     num2=20

     @staticmethod
     def m1():
         num3=30
         print(num3)

         print(demo1.num2)

         print(num1)



demo1.m1()

