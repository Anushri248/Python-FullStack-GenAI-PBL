x=(10,20,30,40,10)

#creating tuple with excatly one element
y=(100,)

#tuples are ordered
for i in x:
    print(i)

#tuples are immutable
#x[5]=50 #-----------Error:TypeError

#tuples are indexed and slicable
print(x[::-1])

#tuples are hetergenous(mixed data types allowed)
tup=(10,"Hello",True,30.50)

#tuples as a dicitnoary key --> tuples are hashable 
dict={(101,'95.6'):"Anushri",(102,'89.5'):'Ram',(103,'55.7'):'Sita'}
print(dict[(101,'95.6')])


#----------tuple methods:
print(x.index(10))      #----> returns index of first occurance

print(x.count(10))      #----> 2

#tuple slicing
print(x[1:4])

#sort tuple
sorted(x)   #--------sorts and return list but doesnt modify original tuple(immutable)
print(x)

sorted_x=sorted(x)
print(tuple(sorted_x))

#--tuple unpacking
person=("Alice","Bob","Charlie","Mike")
name1,name2,name3,name4=person

#--swapping with tuple
a=10
b=20
a,b=b,a


#tuple concatenation

x=(10,20,30,40,10)
y=(100,200)

res=x+y
print(res)


#in operator
if(10 in x):
    print("10 is in tuple x")

    