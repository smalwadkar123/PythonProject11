#List
#Its like a array/arraylist in java
#It can be homogeneous and hetrogeneous

#1.list contains a duplicate item
#2.list maintain order.
#3.List is mutable. we can modify/update/insert remove data
#4.list is declared using []
#5.Data stored in index format

ls=["Amol",101,"A",65.5,"B+","Suresh",101]

#print type of object/variable.
print(type(ls))

#display data
print(ls)

#get size of the data type
print(len(ls))

#get specific data from list
print(ls[0])
print(ls[1])

#Add a data in list append/insert/extend
#Add a new element at last position

ls.append("xyz")
print(ls)

#add a new element in specific position//add a new in between list--->> Right shift operation
ls.insert(1,300)
print(ls)

#add a multiple new element at the end of list
ls.extend(["Akshay","Abhi","Rohit",303])
print(ls)

#Remove data from list--->> pop(), pop(index), remove(object/element)
#Remove element from last position
ls.pop()
print(ls)

#Remove data from specificindex
ls.pop(3)
print(ls)

#Remove Specific element
ls.remove("Abhi")
print(ls)

#Copy list
ls1=ls.copy()
print(ls1)

print("------print all data by using for loop-------")
for i in ls:
    print(i)

print("------print specific data by using for loop-------")
for i in range(3,6):
    print(ls[i])

#Sorting option
ls1=[30,20,50,40,10]
print("------Before sorting------")
print(ls1)

print("------After sorting--> Ascending order-----")
ls1.sort()
print(ls1)

print("------Print no in reverse order")
ls1.reverse()
print(ls1)

print("---------")
s2=[1,5,6,8,4,1,5,8,3,1]

print(s2.index(4))  #print index of the element
print(s2.count(1)) #return/count the element

print("----clear list-----------")
