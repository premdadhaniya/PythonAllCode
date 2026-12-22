f=open("demo.txt","r")
data=f.read()
print(data)
print(type(data))
f.close()

#CODE2  FOR SPECIFIYING NO OF CHAR
f=open("demo.txt","r")
data=f.read(5)
print(data)
f.close()

 #CODE3 FOR READING FILE SPECIFIC 1ST LINE
f=open("demo.txt","r")
line1=f.readline()
print(line1)
line2=f.readline()
print(line2)
f.close()


