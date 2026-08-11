# Python student management 

This project helps us manage students through an easy-to-use interactive console menu.

## How to execute

### You just need to follow these 4 steps


- STEP 1:

    clone the code in a new folder using the repository link with the comand `git clone` like this:

    ``` bash
    git clone https://github.com/YamitGC/prueba-desempe-o.git
    ```


- STEP 2:


    Make sure you have the latest version of Python installed. 

    with this command you can see the version: `python3 --version`

    you need to have `python 3.x `


- STEP 3:


    Go to the `main.py` file, open the terminal there, and run the command  `python3 main.py`


## Features

Its features include an interactive menu that, by typing the option number, takes you to each of the options shown above.

``` bash
        ------------------------------
        ---STUDENT MANAGEMENT MENU---
        ------------------------------
        1. Create student
        2. Read students
        3. Search student
        4. Update student
        5. Delete student
        6. Exit
        ------------------------------

        Enter an option (1-5): 

```

## Example of use

1. Create student

``` bash
Enter the student ID: 1
Enter the student's name: Yamit
Enter the student's age: 17
Enter the student program (engineering, health field, educational sciences, administration): engineering
Enter the student's status(active/inactive): active
Student added successfully.

```

2. List of students

``` bash
List of students
---------------------------------------------
ID: 1
Name: Yamit || Age: 17
Program: engineering || Status: active
---------------------------------------------
```

3. Search student by ID

``` bash
Enter the ID to search for: 1
---------------------------------------------
ID: 1
Name: Yamit || Age: 17
Program: engineering || Status: active
---------------------------------------------

```

4. Update student by ID

``` bash
Enter the ID of student to update: 1
ID found.
Enter the new student program: health field
Enter the student's new status: active
New (program, status) successfully updated!!
```

5. Detele student by ID

``` bash
Enter the ID of student to delete: 1
Student with ID '1' has been successfully deleted
```


## ¡Thanks for your time!

I hope you find this management menu useful.

| Person | social network | Link |
| :--- | :--- | :--- |
| **Yamit GC** | 📧 Email | yamitgc08@gmail.com |
| | 💻 GitHub | github.com/YamitGC |
----------------------------------------------------------------------------