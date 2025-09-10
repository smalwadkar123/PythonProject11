# Polymorphism is a one of the oop's concept where one object shows different behaviour at different stages of lifecycle

# Method Overriding:
# sub class provide specific implementation of method that is already present in Super class /base class
# Before permorming overriding, first we need to perform inheritance

class Grandfather:
    def Home(self):
        print("1BHK")

    def Money(self):
        print("2 Lakh")

class Father(Grandfather):
    def Home(self):
        print("2BHK")
    def Money(self):
        print("2 Lakh")

class son(Grandfather):
    def Home(self):
        print("3BHK")
    def Money(self):
        print("3Lakh")

s=son()
s.Home()
s.Money()

