class Person:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Employee(Person):
    def __init__(self, name="", age=0, employee_id="", salary=0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = salary

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        self.__salary = salary

    def display(self):
        print("\nEmployee Details:")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.__employee_id)
        print("Salary:", self.__salary)

    def __del__(self):
        print("Employee object destroyed.")

class Manager(Employee):
    def __init__(self, name="", age=0, employee_id="", salary=0,
                 department=""):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        print("\nManager Details:")
        super().display()
        print("Department:", self.department)

class Developer(Employee):
    def __init__(self, name="", age=0, employee_id="", salary=0,
                 programming_language=""):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        print("\nDeveloper Details:")
        super().display()
        print("Programming Language:", self.programming_language)

persons = []
employees = []
managers = []
developers = []

print("\n--- Python OOP Project: Employee Management System ---")

while True:

    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Create a Developer")
    print("5. Show Details")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))

        p = Person(name, age)
        persons.append(p)

        print("\nPerson created successfully!")

    elif choice == "2":

        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))

        e = Employee(name, age, emp_id, salary)
        employees.append(e)

        print("\nEmployee created successfully!")

    elif choice == "3":

        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        department = input("Enter Department: ")

        m = Manager(name, age, emp_id, salary, department)
        managers.append(m)

        print("\nManager created successfully!")

    elif choice == "4":

        name = input("\nEnter Name: ")
        age = int(input("Enter Age: "))
        emp_id = input("Enter Employee ID: ")
        salary = float(input("Enter Salary: "))
        language = input("Enter Programming Language: ")

        d = Developer(name, age, emp_id, salary, language)
        developers.append(d)

        print("\nDeveloper created successfully!")

    elif choice == "5":

        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")
        print("4. Developer")

        sub_choice = input("Enter your choice: ")

        if sub_choice == "1":
            for p in persons:
                p.display()

        elif sub_choice == "2":
            for e in employees:
                e.display()

        elif sub_choice == "3":
            for m in managers:
                m.display()

        elif sub_choice == "4":
            for d in developers:
                d.display()

        else:
            print("Invalid choice!")

    elif choice == "6":

        print("\nExiting the system.")
        print("Goodbye!")

        break

    else:
        print("\nInvalid choice! Please try again.")

print("\n--- Subclass Checking ---")

print("Manager is subclass of Employee:",
      issubclass(Manager, Employee))

print("Developer is subclass of Employee:",
      issubclass(Developer, Employee))