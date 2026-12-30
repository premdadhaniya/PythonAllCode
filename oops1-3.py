class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database")

    def welcome(self):
        print("welcome student", self.name)


s1 = student("karan", 87)
s1.welcome()



