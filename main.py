students = {}
def add_students(name,marks):
    students[name] = marks
    print("student added")
def display_students():
    for name, marks in students.items():
        print(name, ":", marks)
add_students("kavithri", 99)
add_students("setha", 98)
display_students()