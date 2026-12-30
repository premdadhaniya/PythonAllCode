class student:
    def __init__(self, fullname):
        self.name = fullname
        print("adding new student in database")


s1 = student("karan")
print(s1.name)

s2 = student("Prem")
print(s2.name)


#2NDDD CODEE OF OOPS 
class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks= marks
        print("adding new student in database")


s1 = student("karan",87)
print(s1.name,s1.marks)

s2 = student("Prem",69)
print(s2.name,s2.marks)




