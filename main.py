from app.student import Student
from app.manager import Student_manager
import sqlite3

manager=Student_manager()
p=sqlite3.connect("students.db")
cr=p.cursor()
cr.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY,name TEXT,age INTEGER,grade TEXT,email TEXT,number INTEGER)")
p.commit()
p.close()

def menu():
    print('''
=============================
systeme students management
=============================
1. Add student
2. Search for student
3. Show all students
4. Remove student
5. Update email of student
6. Update grades of student
7. Top student
8. Number all student
9. Statictic 
10. update phone number
11. Exit
''')
while True:
    menu()
    try :
        choose=input("enter the number of process : ").strip()
        if choose=="1":
            try :
                ga=[]
                id=int(input("enter the id of student you want to add please : ").strip())
                name=input("enter the name of student you want to add please : ").strip().lower()
                age=int(input("enter the age of student you want to add please : ").strip())
                for i in range(4):
                    grade=int(input(f"enter the {i+1} grade of student you want to add please : ").strip())
                    ga.append(grade)
                email=input("enter the email of student you want to add please : ").strip().lower()
                number=int(input("enter the number of student you want to add please : ").strip())
                manager.add_student(id,name,age,ga,email,number)
            except ValueError as e :
                print(f"enter valide information please............!")
        elif choose=="2":
            print("[1] to find student by name [2] to find student by id :")
            try :
                d=input("enter number of search method").strip()
                if d=="1":
                    name=input("enter the name of student please : ").strip().lower()
                    u=manager.find_student_name(name)
                    if u :
                        print(u)
                    else :
                        print("cant found the student !")
                elif d=="2":
                    id=int(input("enter the id of student please : ").strip())
                    u=manager.find_student_id(id)
                    if u :
                        print(u)
                    else :
                        print("cant found the student !")                   
            except ValueError:
                print("enter integer number please ..........!")    
        elif choose=="3":
            u=manager.show_info()
            if u :
                for i in u:
                    print(i)
                    print("*"*50)
        elif choose=="4":
            name=input("enter the name of student you want to deleted please : ").strip().lower()
            u=manager.remove_student(name)
            if u:
                print("the student is deleted sucsusfull ...........!")
            else:
                print("cant fint the student")
        elif choose=="5":
            try:
                id=int(input("enter the id of student you want to updated please : ").strip())
                email=input("enter the new email of student you want to updated please : ").strip().lower()
                u=manager.update_student_email(id,email)
                if u:
                    print("the email of student is updated .......")
                else:
                    print("cant find the student")
            except ValueError as e:
                print (f"enter valid information {e} ............!")
        elif choose=="6":
            gradee=[]
            try:
                id=int(input("enter the id of student you want to updated please : ").strip())
                for i in range(4):
                    g=int(input(f"enter the {i+1} new grade of student please"))
                    gradee.append(g)
                u=manager.update_student_grtade(id,gradee)
                if u :
                    print("the grades is updated..........")
                else:
                    print("cant find the student ........")
            except ValueError as e:
                print (f"enter valid information {e} ............!")
        elif choose=="7":
            u=manager.top_student()
            if u :
                print(u)
            else:
                print("there is no student ......")
        elif choose=="8":
            u=manager.count()
            if u :
                print (f"there is {u} student ..........")
            else:
                print("there is no student .......")

        elif choose=="9":
            manager.statistic()
        elif choose=="10":
            try:
                id=int(input("enter the id of student you want to updated please : ").strip())
                number=int(input("enter the new phone number of student you want to updated please : ").strip())
                u=manager.update_student_number(id,number)
                if u:
                    print("the email of student is updated .......")
                else:
                    print("cant find the student")
            except ValueError as e:
                print (f"enter valid information {e} ............!")
        elif choose=="11":
            break
        else :
            print (" wrrong choose ............")
    except ValueError:
        print("enter integer number please ..........")