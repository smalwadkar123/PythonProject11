# Ex1: Function without parameter
# A function in python is reusable block of code that perform specific task
# It can take inputs (parameters), execute code, and return a result.
# Functions help in organizing and reusing code efficiently.


# def f1():    function declaration ---> defKeyword functionName
def f1():
    print("Hi")   #function body
    print("Hellow")
    print("Sourabh")

f1()  #---> function use

print("----------------")

def add():
    num1=10
    num2=20
    print(num1+num2)
add()

print("----------------")

#Ex2 Function with parameter

def add(num1,num2):
    print(num1+num2)

add(30,40)

print("----------------")

#Exm2.1 Function with integer parameter

def Studentname(FN,LN):
    print("Student Full Name: ",FN)
    print(LN)

Studentname("Sourabh","Malwadkar")

print("----------------")

#Function with all type of parameter

def Studentinfo(name, RollNo, per, Grade):
    print("Student Name: ",name)
    print("Roll No: ",RollNo)
    print("Percentage: ",per)
    print("Grade: ",Grade)

Studentinfo("Sourabh", 12, 20.5,"A")


