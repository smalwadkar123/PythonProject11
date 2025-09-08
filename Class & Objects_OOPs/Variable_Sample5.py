# Ex3:- All variable with same name with nonstatic method

a,b=10,20

class demo1:
    a,b=30,40

    def add(self,a,b):
        print(a+b)
        print(self.a+self.b)
        print(globals()['a']+globals()['b'])

d1=demo1()
d1.add(50,60)

# with static method
# a,b=10,20
#
# class demo1:
#     a,b=30,40
#     @staticmethod
#     def add(a,b):
#         print(a+b)
#         print(demo1.a+demo1.b)
#         print(globals()['a']+globals()['b'])
#
# demo1.add(50,60)
