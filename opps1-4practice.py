class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def hello():
        print("Hello")

    def get_avg(self):
        total = 0
        for val in self.marks:
            total += val
        avg = total / len(self.marks)
        print("hi", self.name, "your avg score is :", avg)


s1 = student("tony starc", [24, 69, 98])
s1.get_avg()
s1.hello()

