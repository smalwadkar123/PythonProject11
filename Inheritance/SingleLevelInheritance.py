class father:
    def car(self):
        print("method car from father class")

    def home(self):
        print("method home from father class")

class son(father):
    def bike(self):
        print("method from son class")

s1=son()
s1.bike()
s1.home()
s1.car()