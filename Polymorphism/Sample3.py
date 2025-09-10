# Ex3: Variable overriding:

# Ex3.1:- print only override child class variable

class parent:
    name="AMOL"

class child(parent):
    name="amol"

c=child()
print(c.name)

# Ex3.2:- print both parent and child class variable

class parent:
    name="SOURABH"

class child(parent):
    name="saurabh"

    def test(self):
        print(super().name)
        print(self.name)

c=child()
c.test()