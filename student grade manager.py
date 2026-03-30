student={}
while(True):
    print("student grade manager:")
    print("1,add student")
    print("2,show all students")
    print("3,show topper")
    print("4,calculate avg marks")
    print("---------------------")
    choice=input("enter the choice")
    if choice=='1':
        name=input("enter the name:")
        marks=int(input("enter the marks:"))
        student[name]=marks
        print("student added successfully")
    elif choice=='2':
        if len(student)==0:
            print("student not found")
        else:
            print(f" no of students {len(student)}")
    elif choice=='3':
        if marks>=95:
            print("topper")
        else:
            print("average")
    elif choice=='4':
        if len(student)==0:
            print("student is not found")
        else:
            avg=sum(student.values())/len(student)
            print("avg of marks",avg)
    else:
        print("exit")
                  
