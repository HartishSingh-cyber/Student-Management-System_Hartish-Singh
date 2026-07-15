class Student:
    students = []

    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "Fail"

    def display(self):
        print("Rollno :", self.roll)
        print("Name    :", self.name)
        print("Marks   :", self.marks)
        print("Grade   :", self.grade())
        

    @classmethod
    def add_student(cls):
        roll = int(input("Enter Roll No: "))

        for s in cls.students:
            if s.roll == roll:
                print("Roll Number Already Exists")
                return

        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Invalid Marks")
            return

        s = Student(roll, name, marks)
        cls.students.append(s)
        print("Student Added Successfully")

    @classmethod
    def view_students(cls):
        if len(cls.students) == 0:
            print("No Students")
        else:
            for s in cls.students:
                s.display()

    @classmethod
    def search_student(cls):
        roll = int(input("Enter Roll No: "))

        found = False
        for s in cls.students:
            if s.roll == roll:
                s.display()
                found = True

        if found == False:
            print("Student Not Found")

    @classmethod
    def update_marks(cls):
        roll = int(input("Enter Roll No: "))

        for s in cls.students:
            if s.roll == roll:
                s.marks = int(input("Enter New Marks: "))
                print("Marks Updated Successfully")
                return

        print("Student Not Found")

    @classmethod
    def delete_student(cls):
        roll = int(input("Enter Roll No: "))

        for s in cls.students:
            if s.roll == roll:
                cls.students.remove(s)
                print("Student Deleted Successfully")
                return

        print("Student Not Found")

    @classmethod
    def show_topper(cls):
        if len(cls.students) == 0:
            print("No Students")
            return

        topper = cls.students[0]

        for s in cls.students:
            if s.marks > topper.marks:
                topper = s

        print("Topper Details")
        topper.display()