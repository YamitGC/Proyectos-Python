from models import validations
from models.archives import save_students
import os  # Standard module for interacting with the file system.

# This function helps keep the code visually cleaner when completing a selected option.
def clean_screen():
    """Clean the console according to the operating system."""
    os.system("cls" if os.name == "nt" else "clear")
    
# Function to create a student with built-in validation calls to prevent incorrect values ​​from being entered.
def create_student(students):
    id = input("Enter the student ID: ")
    while True:
        if not validations.validate_id(id):
            print("Error: The ID must be a positive integer without spaces.")
        elif any(student['id'] == int(id) for student in students):
            print(f"Error: The ID '{id}' is already registered.")
        else:
            break
        id = input("Enter the student ID: ")
    id = int(id)
    
    name = input("Enter the student's name: ")
    while not validations.validate_name(name):
        name = input("Enter the student's name: ")

    age = input("Enter the student's age: ")
    while not validations.validate_age(age):
        age = input("Enter the student's age: ")
    age = int(age)
    
    program = input("Enter the student program (engineering, health field, educational sciences, administration): ").lower()
    while not validations.validate_progam(program):
        program = input("Enter the student program (engineering, health field, educational sciences, administration): ").lower()
        
    status = input("Enter the student's status(active/inactive): ").lower()
    while not validations.validate_status(status):
        status = input("Enter the student's status(active/inactive): ").lower()
        
    student = {
        
        "id": id,
        "name": name,
        "age": age,
        "program": program,
        "status": status
    }
    
    students.append(student)
    save_students(students) # function to save the students in the JSON archive.
    print("Student added successfully.")

# Function that calls all students by iterating through the lists with a for loop
def read_student(students):
    if not students:
        print("There are no registered students")
        return
    
    print("List of students")
    for student in students:
        print("-"*45)
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']} || Age: {student['age']}")
        print(f"Program: {student['program']} || Status: {student['status']}")
        print("-"*45)
        print()

# Function that searches for all students by requesting their ID and then calls it by traversing the list where the student is stored.
def search_student(students):
    if not students:
        print("There are no registered students")
        return
    
    search_by_id = input("Enter the ID to search for: ")
    while not validations.validate_id(search_by_id):
        search_by_id = input("Enter the ID to search for: ")
    search_by_id = int(search_by_id)
        
    found = False
    
    for student in students:
        if search_by_id == student['id']:
            print("-"*45)
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']} || Age: {student['age']}")
            print(f"Program: {student['program']} || Status: {student['status']}")
            print("-"*45)
            print()
            found = True
            break
        
    if not found:
        print(f"Student with ID '{search_by_id}' not found.")

# Function that updates a student's program and status by requesting their ID
def update_student(students):
    if not students:
        print("There are no registered students")
        return
    
    update_by_id = input("Enter the ID of student to update: ")
    while not validations.validate_id(update_by_id):
        update_by_id = input("Enter the ID of student to update: ")
    update_by_id = int(update_by_id)
        
    id_found = None
    
    for student in students:
        if student['id'] == update_by_id:
            id_found = student
            print("ID found.")
            break
    if id_found is None:
        print(f"Student with ID '{update_by_id}' not found.")
        return
    
    new_program = input("Enter the new student program: ")
    while not validations.validate_progam(new_program):
        new_program = input("Enter the new student program: ")
        
    new_status = input("Enter the student's new status: ")
    while not validations.validate_status(new_status):
        new_status = input("Enter the student's new status: ")
        
        
    id_found['program'] = new_program
    id_found['status'] = new_status
    
    save_students(students)
    print("New (program, status) successfully updated!!")

# Function that deletes a student by their ID
def delete_student(students):
    if not students:
        print("There are no registered students")
        return
    
    delete_by_id = input("Enter the ID of student to delete: ")
    while not validations.validate_id(delete_by_id):
        delete_by_id = input("Enter the ID of student to delete: ")
    delete_by_id = int(delete_by_id)
        
    id_found = False
    
    for student in students:
        if student['id'] == delete_by_id:
            students.remove(student)
            save_students(students)
            print(f"Student with ID '{delete_by_id}' has been successfully deleted")
            id_found = True
            break
        
    if not id_found:
        print(f"Student with ID '{delete_by_id}' not found.")