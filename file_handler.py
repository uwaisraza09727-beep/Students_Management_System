from Student import student

File_NAME = "data.txt"

def add_student(student):
    with open(File_NAME, "a") as file:
        file.write(str(student) + "\n")

def get_all_students():
    students = []
    try:
        with open(File_NAME, "r") as file:
            for line in file:
                data = line.strip().split(",")
                students.append(student(*data))
    except FileNotFoundError:
        pass
    return students                          