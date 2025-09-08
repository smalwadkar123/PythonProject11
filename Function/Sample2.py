#Positional parameter

def studentinfo(Name, rollno):
    print("My name is: ",Name)
    print("Roll no: ",rollno)

studentinfo("Rahul",101)
studentinfo(102,"Nilesh")

#Default parameter

def studentinfo2(Name,rollno=10):
    print("My name is: ",Name)
    print("Roll no:", rollno)

studentinfo2("Saket")

#Keyword parameter

def studentinfo3(Name, rollno):
    print("My name is: ",Name)
    print("Roll no: ",rollno)

studentinfo3(rollno=103,Name="Mahesh")    #position dosen't matter