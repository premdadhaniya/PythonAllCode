print("Umiyai",end="$")
print("Amalssd")
print("Umiyai",end=" ")
print("Amalssd")
#DEFAULT PARAMETER
def calc_Pro(a=1,b=2):
    print(a*b)
    return a*b
calc_Pro()
calc_Pro(2,4)

#PRACTISE QUESTION WAF to print length of list
cities=["delhi","ahemdabad","navsari","pune","mumbai"]  
def print_len(list):
    print(len(list))

print_len(cities)

#PRACTISE QUESTION WAF to print elements of a list in single line
hero=["SPIDER","IRONMAN","CAPTIAN","STRANGE"]
def print_list(list):
    for item in list:
        print(item,end=" ")

print_list(hero)
#WAF To print factorial of a n
n=5

def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)

factorial(5)

def converter(usd_value):
    inr_value=usd_value*83
    print(usd_value,"USD=",inr_value,"INR")

converter(12)