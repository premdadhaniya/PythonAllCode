num=[1,2,3,4]
for i in num:
    print(i)

#PRINT ELEMENT OF LIST
list=[1,4,9,16,25,36,49,69,100]
for i in list:
    print(i)

#SEARCH FOR ELEMENT X
num1=[1,4,9,16,25,36,49,69,100]
x=int(input("Enter Number to search"))
for i, num in enumerate(num1):
    if num == x:
        print("Number found at index", i)
        break
    i+=1
else:
    print("Not Found")