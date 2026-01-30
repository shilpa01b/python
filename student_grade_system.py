# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 10:43:51 2026

@author: shilp
"""

#initializing dictionary
student_grades = { }

#Adding new student
def add_students(name, grade):
    student_grades[name] = grade
    #[shilpa] = 100

    print(f"added {name} with a {grade}")
    #added sagar with a 100


#update a student
def update_student(name, grade):
    if name in student_grades:
        student_grades[name] = grade
        #shilpa = 200
        print(f"{name} with marks are updated {grade}")

    else:
        print(f"{name} is not found!")

#delete a student
def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"{name} has been successfully deleted")

    else: 
        print(f"{name} is not found!")

#view all students
def display_all_students():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"{name} : {grade}")


        else:
            print("no students found/added")

def main():
    while True:
        print('\n student grades management system')
        print("1.Add Student")
        print("2.Update Student")
        print("3.Delete Student")
        print("4.View Student")
        print("5.Exit")

        choice = int(input("Enter your choice = "))
        if choice==1:
            name = input("Enter student name =")
            grade = int(input("Enter student grade ="))
            add_students(name , grade)

        elif choice==2:
            name = input("Enter student name =")
            grade = int(input("Enter student grade ="))
            update_student(name , grade)

        elif choice==3:
            name = input("Enter student name =")
            delete_student(name)
        
        elif choice==4:
            display_all_students()

        elif choice==5:
            print("Closing the program...")
            break

        else:
            print("Invalid input")
            
if __name__ == "__main__":
    main()            
























