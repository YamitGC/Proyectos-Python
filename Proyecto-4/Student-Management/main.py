# Import what is necessary so that in the menu it is only necessary to call its function with its parameter

from database.studentsDB import students
from models.services import *

# The main function is defined, and within this function I call all the other imported functions so that the project runs.
def main():
    option = ""
    
    while option != "6":
        
        print("-"*30)
        print("---STUDENT MANAGEMENT MENU---")
        print("-"*30)
        print("1. Create student")
        print("2. Read students")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")
        print("-"*30)
        print()
        
        option = input("Enter an option (1-5): ")
        
        if option == "1":
            clean_screen()
            create_student(students)
        elif option == "2":
            clean_screen()
            read_student(students)
        elif option == "3":
            clean_screen()
            search_student(students)
        elif option == "4":
            clean_screen()
            update_student(students)
        elif option == "5":
            clean_screen()
            delete_student(students)
        elif option == "6":
            print("See you later...")
        else:
            clean_screen()
            print("Invalid option, try again.")


# This helps to execute all the code without interference between functions.       
if __name__ == "__main__":
    main()