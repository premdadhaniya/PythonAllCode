#FIND SUM OF FIRST N NUMBER USING WHILELOOP
num=int(input("Enter a number for addition:"))
sum=0
for i in range(1,num+1):
    sum+=i
print("total sum =",sum)

#FACTORIAL OF FIRST N NUMBER
n=int(input("Enter A Number :"))
factorial=1
for i in range(1,n+1):
    factorial*=i
print("Factorial Of NUMBER is", factorial)