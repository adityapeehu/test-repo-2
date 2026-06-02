Student={}
while True:
    print("\n---STUDENT MANAGER APP---")
    print("1.Add student")
    print("2.View Students")
    print("3.Check Result")
    print("4.Exit")

    choice=input("Enter your choice")
    if choice=="1":
        name=input("Enter student name")
        marks=int(input("Enter marks:"))
        Student[name]= marks
        print(f"{name}successfully Added!")
    elif choice=="2":
        if not Student:
            print("No student found")
        else:
            for name,marks in Student.items():
                print(name,":",marks)
    elif choice=="3":
        name=input("Enter student name:")
        if name in Student:
            marks=Student[name]
            if marks>=40:
                print("Pass")
            else:
                print("Fail")
        else:
            print("Student Not Found") 
    elif choice=="4":
        print("Exiting----")
        break
    else:
        print("Invalid")
        


                      

