#If Else With Traffic Light
light=input("Light :")
if (light == "red"):
    print("Stop")
elif(light == "Yellow"):
    print("Look")
elif(light == "Green"):
    print("Go")
else:
    print("Light Is Broken")

#GRADE OF STUDENT
marks=int(input("Marks: "))
if (marks>=90):
    print("A")
elif (marks>=80 and marks < 90):
    print("B")
elif (marks>=70 and marks <80):
    print("C")
else:
    print("D")
