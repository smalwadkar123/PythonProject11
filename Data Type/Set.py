#SET

#1. List allow duplicate & set doesn't allow duplicate values
#2. List maintain order &set doesn't maintain order
#3. List support indexing & set doesnot support indexing

#4. set is declared using {}

#Creating a set

st={"Amol", 101, 'A', 30, 101, "Rakesh"}

print(st)

#get size of set
print(len(st))

#print(st[1])
print(list(st)[1])

#Adding a element
st.add(66)
print(st)

#Add multiple elements
st.update([-55,-66])
print(st)

#remove elements
st.remove(30)
print(st)

print("------Copying Set--------")
st1=st.copy()
print(st1)

print("------Sorting Set--------")
st1={90,60,70,30,10}
sorted_set=sorted(st1)
print(sorted_set)

print("------clearing set------")
st.clear()
print(st)

print("--------convert set to list---------")
s4={50,40,80,50,30}
print(type(s4))


s5=list(s4)
print(s5)
print(type(s5))
print(s5[1])

print("-------reverse operation----------")
s5.reverse()
print(s5)