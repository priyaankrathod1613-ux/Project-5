# Employee Management System (Python OOP)

## Project Overview

The Employee Management System is a simple Python-based project developed using Object-Oriented Programming (OOP) concepts.

It allows users to create and manage different types of records, including Persons, Employees, Managers, and Developers. Users can also display their details through a menu-driven interface.

## Features

- Create a Person.
- Create an Employee.
- Create a Manager.
- Create a Developer.
- Display details of all created objects.
- Store multiple records using lists.
- Check class inheritance using `issubclass()`.
- Define a destructor using `__del__()`.

## OOP Concepts Used

### 1. Class and Object
Created four classes: `Person`, `Employee`, `Manager`, and `Developer`. Objects are created to store individual details.

### 2. Inheritance
- `Employee` inherits from `Person`.
- `Manager` inherits from `Employee`.
- `Developer` inherits from `Employee`.

### 3. Encapsulation
Employee ID and Salary are private attributes. Getter and Setter methods are used to access and modify them.

### 4. Constructor (`__init__`)
Initializes object attributes when an object is created.

### 5. Destructor (`__del__`)
Defines a message to be displayed when an Employee object is destroyed. The exact time a destructor runs can depend on Python's object lifecycle and implementation.

### 6. Method Overriding
The `display()` method is overridden in the `Employee`, `Manager`, and `Developer` classes.

### 7. Super Function
`super()` calls methods and constructors from the parent class.

### 8. issubclass()
Checks whether `Manager` and `Developer` are subclasses of `Employee`.

## Classes and Attributes

| Class | Attributes |
|---|---|
| Person | Name, Age |
| Employee | Name, Age, Employee ID, Salary |
| Manager | Name, Age, Employee ID, Salary, Department |
| Developer | Name, Age, Employee ID, Salary, Programming Language |

## Project Menu

1. Create a Person
2. Create an Employee
3. Create a Manager
4. Create a Developer
5. Show Details
6. Exit

## How to Run

1. Install Python on your computer.
2. Save the program as `employee_management.py`.
3. Open a terminal in the project folder.
4. Run:

```bash
python employee_management.py
```

## Sample Output

```text
--- Python OOP Project: Employee Management System ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Create a Developer
5. Show Details
6. Exit

Enter your choice: 3

Enter Name: Priyaank
Enter Age: 20
Enter Employee ID: EMP101
Enter Salary: 35000
Enter Department: IT

Manager created successfully!
```

## Subclass Checking

At the end of the program, `issubclass()` checks the inheritance relationship.

```text
--- Subclass Checking ---

Manager is subclass of Employee: True
Developer is subclass of Employee: True
```

## Technologies Used

- **Programming Language:** Python
- **Concept:** Object-Oriented Programming (OOP)
- **IDE:** Visual Studio Code

## Conclusion

This project demonstrates Python OOP concepts such as inheritance, encapsulation, polymorphism through method overriding, constructors, destructors, and the use of `super()` and `issubclass()`.

It provides a basic understanding of how classes and objects work together in a menu-driven Employee Management System.

## Project Folder Structure

```text
Employee-Management-System/
├── employee_management.py
└── README.md
```
