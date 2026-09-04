from .student import Student
import sqlite3
import ast
class Student_manager:

    def __init__(self):
        self.students = []

    def __str__(self):
        return f"{self.students}"

    def __repr__(self):
        return f"{self.students}"

    def add_student(self, id, name, age, grade, email):
        s = Student(id, name, age, grade, email)

        p = sqlite3.connect("student.db")
        cr = p.cursor()

        cr.execute(
            "INSERT INTO student (id,name,age,grade,email) VALUES(?,?,?,?,?)",
            (s.id, s.name, s.age, str(s.grade), s.email)
        )

        p.commit()
        p.close()

        return True

    def find_student_name(self, name):
        p = sqlite3.connect("student.db")
        cr = p.cursor()

        cr.execute(
            "SELECT * FROM student WHERE name=?",
            (name,)
        )

        b = cr.fetchone()
        p.close()

        if b:
            return b

        return None

    def find_student_id(self, id):
        p = sqlite3.connect("student.db")
        cr = p.cursor()

        cr.execute(
            "SELECT * FROM student WHERE id=?",
            (id,)
        )

        b = cr.fetchone()
        p.close()

        if b:
            return b

        return None

    def show_info(self):
        b = self.connect_db_all("SELECT * FROM student")

        if b:
            return b

        return None

    def remove_student(self, name):

        rowcount = self.edit(
            "DELETE FROM student WHERE name=?",
            (name,)
        )

        if rowcount == 1:
            return True

        return False

    def update_student_email(self, id, new_email):

        rowcount = self.edit(
            "UPDATE student SET email=? WHERE id=?",
            (new_email, id)
        )

        if rowcount == 1:
            return True

        return False

    def update_student_grtade(self, id, new_grade):

        rowcount = self.edit(
            "UPDATE student SET grade=? WHERE id=?",
            (str(new_grade), id)
        )

        if rowcount == 1:
            return True

        return False

    def top_student(self):

        best = 0
        t = 0

        b = self.connect_db_all("SELECT * FROM student")

        if not b:
            return None

        for i in b:

            f = self.a_v(ast.literal_eval(i[3]))

            if best == 0 or f > t:
                t = f
                best = i

        return best

    def count(self):
        b = self.connect_db("SELECT COUNT(*) FROM student")

        if b:
            return b[0]

        return None

    def statistic(self):

        best = 0

        b = self.connect_db_all("SELECT * FROM student")

        if not b:
            return None

        for i in b:

            g = ast.literal_eval(i[3])
            p = self.a_v(g)

            if p > best:
                best = p

        print(f"the high avrage is {best}")

        down = best

        for i in b:

            g = ast.literal_eval(i[3])
            p = self.a_v(g)

            if p < down:
                down = p

        print(f"the lowest avrage is {down}")

        summ = 0

        for i in b:

            g = ast.literal_eval(i[3])
            p = self.a_v(g)

            summ = summ + p

        print(f"the avrage of class is {summ / len(b)}")

    def a_v(self, gr):

        if gr:
            av = sum(gr) / len(gr)
            return av

        return None

    def connect_db(self, v):

        p = sqlite3.connect("student.db")
        cr = p.cursor()

        cr.execute(v)

        b = cr.fetchone()

        p.close()

        return b

    def connect_db_all(self, v):

        p = sqlite3.connect("student.db")
        cr = p.cursor()

        cr.execute(v)

        b = cr.fetchall()

        p.close()

        return b

    def edit(self, v, n):

        p = sqlite3.connect("student.db")
        cr = p.cursor()

        cr.execute(v, n)

        p.commit()

        result = cr.rowcount

        p.close()

        return result