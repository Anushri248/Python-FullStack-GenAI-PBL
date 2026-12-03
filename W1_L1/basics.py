def calculate_res(marks):
    total=0
    for mark in marks:
        total+=mark
    per=(total/(len(marks)*100))*100
    avg=total/len(marks)
    return total,per,avg

def display_details(roll,name,age,marks):
    print("---------------------------------------")
    print("Student Details:\n")
    print(f"Roll:{roll}\tName:{name}\tAge:{age}")
    print(f"Marks:")
    for mark in marks:
        print(f"{mark}")
    print("---------------------------------------")

def calulate_grade(per):
    if(per>=85 and per<=100):
        print("Grade: A")
    elif(per>=70 and per<=84):
        print("Grade: B")
    elif(per>=50 and per<=69):
        print("Grade: C")
    elif(per>=35 and per<=49):
        print("Grade: D")
    elif(per>0 and per<=34):
        print("Grade: Fail")
    else:
        print("Invalid marks or percentage")
    print("---------------------------------------")



roll=int(input("Enter Roll no: "))
name=input("Enter Name: ")
age=int(input("Enter Age: "))

marks=[]
ip=int(input("How many subjects?"))
for i in range(1,ip+1):
    m=int(input("Enter Marks: "))
    marks.append(m)

choice=1

while(choice):
    print("=========================================================================")

    choice=input("Menu:\n1)Display Student Details\n2)Display result\n3)Exit\nEnter choice(1,2,3):")
    match(choice):
        case '1':
            display_details(roll,name,age,marks)
        case '2':   
            total,per,avg= calculate_res(marks)
            print(f"Total:{total}\tPercentage:{per:.2f}\tAverage:{avg}")
            calulate_grade(per)
        case '3':
            print("Program Ended\nThank you!")
            print("----------------------------------------------")
            break
        case _:
            print("Wrong input! \nPlease try again!")