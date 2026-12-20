#RECURSIve function
def show(n):
    if (n==0):
        return
    print(n)
    show(n-1)

show(5)

#FACTORIAL
def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*factorial(n-1)

print(factorial(6))


#WA Recursive func to calculate sum of 1st n natural no
def calc_sum(n):
    if (n==0):
        return 0
    else:
        return calc_sum(n-1)+n

print(calc_sum(6))

#RECURSIVE function to print all element in a list
def print_list(items, idx=0):
    if (idx == len(items)):
        return
    print(items[idx])
    print_list(items, idx + 1)

fruits=["mango","apple","guvava"] 
print_list(fruits)


