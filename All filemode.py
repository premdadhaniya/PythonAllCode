#r+ adds at the starting of file as pointer is at starting
f=open("demo1.txt","r+")
f.write("Prem")
print(f.read())
f.close()