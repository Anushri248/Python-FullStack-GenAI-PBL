numbers={10,20,30,10,50}
print(numbers)  #avoids duplicates

strings={'Apple','Banana','Mango','Guava'}
print(strings)

mixed={100,True,'Hello',90.4}
print(mixed)

emptyset=set()
print(emptyset)

temp=set([10,20,30,40])
print(temp)

lst=[1,2,3,4,2,6,3,4]
my_set=set(lst)
print(my_set)

# add()	Add one element
my_set.add(100)
print(my_set)

# update()	Add multiple elements
my_set.update([200,300,400])
print(my_set)

# remove()	Removes an element; raises KeyError if absent
my_set.remove(100)
print(my_set)
#my_set.remove(900)---------------------KeyError

# discard()	Removes an element; no error if absent
my_set.discard(1)
print(my_set)
my_set.discard(900)  #--------------No Error

# pop()	Removes and returns an arbitrary element
print(my_set.pop())

# clear()	Removes all elements
my_set.clear()
print(my_set)

#set iteration

for i in numbers:
    print(i)        #---sets are not indexed, no fixed position

if(10 in numbers):
    print("10 exists in numbers list")

print("len of set=",len(numbers))


#--------------------------------
#   SET operations
#--------------------------------
python_students = {"Ram", "Sita", "Anushri", "Rohan"}
java_students = {"Ram", "Sita"}

print(python_students.union(java_students))
print(python_students.intersection(java_students))
print(python_students.difference(java_students))
print(python_students.symmetric_difference(java_students))

print(python_students.issubset(java_students))
print(python_students.issuperset(java_students))
print(python_students.isdisjoint(java_students))


# ==========================================
# COLLEGE COURSE ENROLLMENT MANAGEMENT
# =========================================
python_students = {"Ram", "Sita", "Anushri", "Rohan", "Karan"}
java_students = {"Sita", "Karan", "Anushri", "Priya"}
django_students = {"Ram", "Anushri", "Priya", "Rahul"}

# 1. All unique students enrolled in any course
all_students = python_students | java_students | django_students
print("1. All unique students:", all_students)

# 2. Students enrolled in both Python and Java
common_students = python_students & java_students
print("2. Python and Java students:", common_students)

# 3. Students enrolled in Python but not Java
python_only = python_students - java_students
print("3. Python but not Java:", python_only)

# 4. Students enrolled in exactly one of Python or Java
exactly_one = python_students ^ java_students
print("4. Exactly one course:", exactly_one)

# 5. Students enrolled in all three courses
all_three = python_students & java_students & django_students
print("5. All three courses:", all_three)

# 6. Students enrolled in Python or Django but not both
python_django = python_students ^ django_students
print("6. Python or Django but not both:", python_django)

# 7. Check whether a student is enrolled in Python
student_name = input("Enter student name to search: ")

if student_name in python_students:
    print(student_name, "is enrolled in Python")
else:
    print(student_name, "is not enrolled in Python")

# 8. Add a new student to Django
django_students.add("Meera")
print("8. Updated Django students:", django_students)

# 9. Remove a student from Java
java_students.discard("Karan")
print("9. Updated Java students:", java_students)

# 10. Total number of unique students
all_students = python_students | java_students | django_students
print("10. Total unique students:", len(all_students))