#Dictionary:

#Data Stored in Key and value format
#Key must be unique and immutable
#values can be of any data type and duplicated are allowed

#Dictionaries are unordered in python 3.6 and earlier and now they maintain insertion order from python 3.7++

dict2={1:"Mahesh",2:300,3:'A',4:"Mahesh"}
print(dict2)

dict1={1:"Ramesh",2:"Suresh",3:"Sourabh"}
print(dict1)

print("------Print length of dictionary------")
print(len(dict1))

print("----get the value of specific key-----")
print(dict1[1])


print("--------------Add new K_V pair---------------")

dict1[4]="kamlesh"
print(dict1)

print("-------------Update / Modify data -------------------")

dict1[3]="Mohit"
print(dict1)

print("------------Remove any Key-Value Pair---------------")

dict1.pop(3)
print(dict1)

print("------------print last inserted items------------")
dict1.popitem()
print(dict1)

print("-----------check if key exist------------------")
print(1 in dict1)



print("----------get all keys------------")
dict1.keys()
print(dict1)
for key in dict1.keys():
    print(key)

print("------------get all values-------------")
dict1.values()
print(dict1)

for value in dict1.values():
    print(value)

print("-----------print all key-values items-----------------")

dict1.items()
print(dict1)

for item in dict1.items():
    print(item)