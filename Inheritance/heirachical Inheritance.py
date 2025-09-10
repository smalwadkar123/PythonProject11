# Multiple subclasse acquire property of one super clas or base class

class Father():
    def home(self):
        print("Base House")

class son1(Father):
    def scooty(self):
        print("Scooty Bike")

class son2(Father):
    def FZ(self):
        print("FZ Bike")

s2=son2()
s2.FZ()
s2.home()


s1=son1()
s1.home()
s1.scooty()
