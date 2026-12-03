employees={"id":1,"name":"Ramu","age":35,"department":"sales","salary":4000}

#iterate through k,v pairs
for key,value in employees.items():
    print(key," ",value)

#using keys(),values()
for key in employees.keys():
    print(key,end=" ")

for value in employees.values():
    print(value,end=" ")

#get values with using keys
for emp in employees:
    print(employees.get(emp))


# update existing element or Add new element into the dictinary
employees.update({'location':'Pune'})
print(employees)

employees.update({'salary':9000})

print(employees.get('id'))

#check key exists
if 'name' in employees:
    print("Key 'name' exists..")


#----------delete 
#del employees["age"]
print(employees)

print("removed value is=",employees.pop("salary"))

employees.clear()
print(employees)

del employees
#print(employees) -----------> error


#creating nested dictionary
employees={
    1:{"name":"Ram","age":25,"department":"Development","salary":400,"locations":("Pune","Mumbai")},
    2:{"name":"Sita","age":30,"department":"sales","salary":600},
    3:{"name":"Kalyan","age":32,"department":"Development","salary":560}
}
print(employees[1])  
print(employees[1]['name'])
print(employees[2].get('name'))
print(employees[1]['locations'])
print(employees[1]['locations'][1])

print("printing all employee name")
for id in employees:
    print(employees.get(id).get('name'))

print("-------print employees belonging to development dept")
for emp in employees.values():
    if(emp.get('department')=='Development'):
        print(emp)

print("-----total salary of all employees")
total=0
for emp in employees.values():
    total+=emp.get('salary')
print("total salary=",total)

print("------adding new element")
employees.update({4:{"name":"Aarti","age":22,"department":"Sales","salary":500}})
print(employees)

#update emp salary
employees.update({employees[1].get('salary'):800})
print(employees[1])

