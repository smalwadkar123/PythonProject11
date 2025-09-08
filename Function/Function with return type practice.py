def studentname():
    name="Sourabh"

    return name

s1=studentname()

print(s1)

def studentdetails():

    name1="nnn"
    name2="mmm"

    return name1, name2

name3, name4=studentdetails()

print(name3,name4)

def add():

    num1=30
    num2=38

    num3=num1+num2
    return num3

num4 =add()
print(num4)

def addmult(num1,num2):

    num3=num1+num2
    num4=num1*num2

    return num3,num4

addvalue, multvalue=addmult(20,78)
print(addvalue, multvalue)



