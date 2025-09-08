print("---------# Ex2.1: Constructor With Parameter------------")

class demo2:

    def __init__(self,name):

        print("with para conctructor is running", name)
        self.name1=name  #converting local variable info into class variable


    def m1(self):
        print("method m1 running")
        print(self.name1)


d2=demo2("amol")
d2.m1()