#Function with return type

def studentname():
    name="Sourabh"
    return name

S1=studentname()
print(S1)

def add():
    num1=20
    num2=30
    num3=num1+num2
    return num3

num4=add()
print(num4)
#or
#print(add())


def getaddmul(num1,num2):
    add=num1+num2
    mul=num1*num2
    return add,mul

addValue,mulValue=getaddmul(30,40)
print(addValue,mulValue)
#or
#print(getaddmul(30,40))

def getstudentdetails():
    name1="hhhh"
    name2="kkkk"
    return name1,name2
name4,name5=getstudentdetails()
print(name4,name5)


