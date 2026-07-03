class Student:
    def __init__(self, roll_no, name):
        self.name = name
        self.roll_no = roll_no
        self.__marks = {}
    def get_mark(self):
        return self.__marks
    
    def add_mark(self, subject, marks):
        self.__marks[subject] = marks

    def calculate_average(self):
        if not self.__marks:
            return 0
        total=sum(self.__marks.values())           
        average = total/len(self.__marks)
        return average

    def is_passed(self):
        if not self.__marks:
            print(f"{self.name} has no marks recorded.")
            return False
        
        has_passed = all(mark>=35 for mark in self.__marks.values())
        if has_passed:
            print(f"{self.name} has passed")
            return True
        else:
            print(f"{self.name} has failed")
            return False 

    def calculate_gread(self):
        print("Grade: ", end="")
        #TODO:fix this. not working properly
        percentage = self.calculate_average()
        if percentage >= 90:
            print("A")
        elif percentage >=85:
            print("B")
        elif percentage >=35:
            print("C")
        else:
            print("Fail")

class ReportCard:
    @staticmethod
    def generate(student:Student):
        student_marks = student.get_mark()
        print(f"\nName: {student.name}\tRoll No.: {student.roll_no}")
        print("------marks------")
        for subject, marks in student_marks.items():
            print(f"{subject} - {marks}")
        print("-----------------")
        print(f"Average:{student.calculate_average():.2f}")
        student.is_passed()
        student.calculate_gread()
        print("\n")

class ClassRoom:
    def __init__(self, grade, section):
        self.grade =grade
        self.section = section
        self.students = []
    
    def add_student(self, student):
        self.students.append(student)

    def calculate_class_average(self):
        if not self.students:
            return 0
        total_class_average = sum(student.calculate_average() for student in self.students)
        return total_class_average / len(self.students)

    def get_student_list(self):
        print(f"\n---Student list (Class {self.grade}-{self.section})---")
        for  student in (self.students):
            print(f"{student.roll_no}. {student.name}")

my_class = ClassRoom("10", "A")

print("\n---setup: Enter 6 subject for yoyr class---")
subjects = []
for i in range (1, 7):
    sub_name = input(f"Enter subject {i} name:- ")
    subjects.append(sub_name)

def display_menu():
    print("\n----Student Menu----")
    print("1. Add student")
    print("2. Add Marks")
    print("3. show Report Card")
    print("4. Exit")

while(True):
    display_menu()
    choice = int(input("Enter your choice:- "))

    if choice == 4:
        print("Goodbye!")
        break

    if choice in {1, 2, 3}:
        if choice == 1:
            roll = int(input("Enter roll no.:- "))
            name = input("Enter name:-")

            new_student = Student(roll,name)
            my_class.add_student(new_student)
            print("Student added")

        elif choice == 2:
            roll = int(input("Enter roll no. to add marks:- "))

            found_student = None
            for s in my_class.students:
                if s.roll_no == roll:
                    found_student = s
                    break
                
            if found_student:
                print("\n---Select subject---")
                for index, subject in enumerate(subjects, 1):
                    print(f"{index}. {subject}")                   
                sub_choice = int(input("Choice subject number (1-6):- "))

                if 1<= sub_choice <= 6:
                    sub = subjects[sub_choice - 1]
                    marks = float(input(f"Enter marks for {sub}:- "))

                    found_student.add_mark(sub, marks)
                    print(f"Marks added successfully for {sub}!")
                else:
                    print("Invalid subject choice!")
            else:
                print("Student not found!")

        elif choice == 3:
            roll = int(input("Enter roll no. for report card:- "))

            found_student = None
            for s in my_class.students:
                if s.roll_no == roll:
                    found_student = s
                    break

            if found_student:
                ReportCard.generate(found_student)

            else:
                print("Student not found!")

