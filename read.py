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

 #CODE3 FOR READING FILE SPECIFIC  LINE
f=open("demo.txt","r")
line1=f.readline() #1 TIME USE GIVE 1ST LINE
print(line1)
line2=f.readline() #2ND TIME USE GIVE 3RD LINE
print(line2)
f.close()


