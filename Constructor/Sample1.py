# A constructor is a special method called __init__ (double underscore init double underscore). It's used to initialize objects
# of a class
#
# Diff between Methods & Constructor
# Methods:
# 		Give any name
# 		Returns value
# 		Can take any parameter/Arguments
# 		Use object to call/invoke methods
#
# Constructor:
# 	          Name is fixed      -       def_ _init_ _(self)
# 	          Will not return any value
# 	          Can take any parameter/Arguments
# 	          Will be called at the time of object creation itself

print("-------#Ex1- Constructor without parameter------")

class demo1:

    # use 1: initialize object -> copy all members of class into object

    def __init__(self):                                     #constructor declaration

        print("running without parameter constructor")        #constructor body

    def m1(self):
        print("running method m1")

d1=demo1()
d1.m1()

