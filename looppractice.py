#PRINT NUMBER FROM 1 TO 100
i=1
while i<=100:
    print(i)
    i+=1
#PRINT NUMBER FROM 100 TO 1
j=100
while j>=1:
    print(j)
    j-=1
#PRINT MULTIPLICATION TABLE OF N
n=int(input("Enter A number :"))
i=1
while i<=10:
    print(n, "*", i, "=", n*i)
    i+=1

#PRINT THE ELEMENTS OF FOLLOWING LIST USING LOOP
#[1,4,9,16,25,36,49,69,81,100]
List=[1,4,9,16,25,36,49,69,81,100]
i=0
while i<len(List):
    print(List[i])
    i+=1

#SEARCH AN ELEMENT FROM TUPLE
T=(1,4,9,16,25,36,49,69,81,100)
x=int(input("Enter A number from Tuple"))
i=0
while i<=len(T)-1:
    if(T[i]==x):
        print("found at index", i)
    else:
        print("number not in tuple")
    i+=1
