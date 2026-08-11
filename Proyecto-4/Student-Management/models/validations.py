# Function that validates that the ID is not written with spaces, empty, a string, or a negative number.
def validate_id(id):
    try:
        if " " in id:
            print("Error: Spaces are not allowed in the ID.")
            return False
        id_empty = id.strip()
        if not id_empty:
            print("Error: The ID cannot be empty.")
            return False
        if not id_empty.isdigit():
            print("Error: The ID must be a positive integer.")
            return False
        return True
    except ValueError:
        print("Error: You must enter an integer for the ID.")
        return False

# Function that validates that the name is not empty or numbers.
def validate_name(name):
    if not name.replace(" ", "").isalpha():
        print("Error, you must only enter letters.")
        return False
    return True

# Function that validates that the age is not a string or float, a negative number, or greater than 120 years.
def validate_age(age):
    try:
        age = int(age)
        if age < 0:
            print("Error: You cannot enter a negative age.")
            return False
        elif age > 120:
            print("Error: invalid age")
            return False
        return True
    except ValueError:
        print("Error: You must enter an integer for the age.")
        return False

# validates that the programs are those that are in the tuple
def validate_progam(program):
    valid_programs = ("engineering","health field","educational sciences","administration")
    if program.lower() in valid_programs:
        return True
    else:
        print("Invalid program (valid programs: engineering, health field, educational sciences, administration).")
        return False

# validate that the statuses are those in the tuple
def validate_status(status):
    valid_status = ("active","inactive")
    if status.lower() in valid_status:
        return True
    else:
        print("Invalid status (valid status: active, inactive).")
