#=========================================================
#       LIST
#=========================================================

students=['Ram','Sita','Geeta','Shyam']
print(students)

#insert at end
students.append('Ramu')
print(students)

#inset at specific location
students.insert(3,'Sita')
print(students)

#count how many times 'sita' appears in list
cnt=students.count('Sita')
print("count how many times 'sita' appears in list=",cnt)

#add multiple elements at once
students.extend(['Rohan','Kartik'])
print(students)

students.append(['Anushri','Rishita'])
print(students)

#Removes first matching record
students.remove('Sita')
print(students)

#Remove last element
students.pop()
print(students)

#Search element at specific index
print("Element at index 3=",students[3])

#Update elements at specific index
students[1]='Komal'
print(students)

print(students.index('Komal'))

#list slicing: printing every second student
print(students[0:len(students):2])

#Sort alphabetically
students.sort()
print(students)

#Reverse the list
students.reverse()
print(students)

#Count total number of students
total_stud=len(students)
print("Total students=",total_stud)

#last two eleements
print(students[-2::1])

#taking user input into list
num_lst=[]
ip=int(input("How many list elements you want to enter?"))
for i in range(1,ip+1):
    x=int(input(f"Enter integer element {i} :"))
    num_lst.append(x)


print("your list is:")
for i in num_lst:
    print(i,end=" ")

#sum of all elements
sum_all=sum(num_lst)
print("sum of all elements=",sum_all)

sum_all=0
for i in num_lst:
    sum_all+=i
print("sum of all elements=",sum_all)


#nested list
lst= [100,200,300,400,500,["Anu","Ram","Sita"],600,700]
print(lst[5])   #--->["Anu","Ram","Sita"]
print(lst[5][1])  #-----> Ram

