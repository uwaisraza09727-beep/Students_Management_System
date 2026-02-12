from file_handler import add_student, get_all_students
from Student import student
def menu():
    print("\n--- Student Manafement System ---")
    print("1. Add Student ")
    print("2. View Student ")
    print("3. exit")

while(True):
    menu()
    choice = input("Enter Choice: ")

    if choice == "1":
        stu_Id = input("Id: ")
        name = input("name: ")
        age = input("age: ")
        course = input("course: ")

        student = student(stu_Id, name, age, course) 
        add_student(student)   
        print("Student Added Successfully")

    elif choice == "2":
        students = get_all_students()
        if not students:
            print("❌ No students found")
        else:
            for s in students:
                print(s.student_id, s.name, s.age, s.course)


    elif choice == "3":
        print("Exiting....")
        break

    else:
         print("invalid choice ")  
                 