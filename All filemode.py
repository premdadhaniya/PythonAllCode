#r+ adds at the starting of file as pointer is at starting
f=open("demo1.txt","r+")

f.write("Prem")
#HERE IT WILL READ FROM 2ND PREM AS CURSOR IS AT THERE
print(f.read())
f.close()   