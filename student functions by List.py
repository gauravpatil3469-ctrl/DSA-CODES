students=[]
#inserting
def insert_student():
    position =int(input("Enter position:"))
    roll =int(input("Enter roll no:"))
    name=input("Enter Name:")
    cgpa=float(input("Enter Cgpa:"))

    student = [roll,name,cgpa]

    if 0 <=position <=len(student):
      students.insert(position,student)
      print("students inserted successfully")
    else:
     print("invalid position")
 #deleting
def Delete_student():
        roll=int(input("Enter a roll no to Delete: "))
        for student in students:
                    if student[0]==roll:
                        students.remove(student)
                        print("Deleted successfully")
                    else:
                        print("Student not found")
#searching
def search_student():
    roll= int(input("Enter a roll no to serach: "))
    for student in students:
        if student[0] == roll:
            print("Student found")
            print("Roll no : ",student[0])
            print("Name : ",student[1])
            print("CGPA : ",student[2])
            return
        
    print("Student not found")
#Display
def display_student():
        if len(students)==0:
            print("No student record found:")
        else:
            print("student records\n")
            for student in students:
                 print(student[0],"\t",student[1],"\t",student[2],"\t")
#main
while True:
     print("\n1.insert students")
     print("2.remove students")
     print("3.search students")
     print("4.Display students")
     print("5.Exit")
     choice =int(input("Enter your choice:"))
     if choice==1:
          insert_student()
     if choice==2:
          Delete_student()
     if choice==3:
          search_student()
     if choice==4:
         display_student()
     
    

                       
                


