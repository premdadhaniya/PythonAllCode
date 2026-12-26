f=open("demo1.txt","w+")

#f.write("Prem")
#HERE IT WILL READ FROM 2ND PREM AS CURSOR IS AT THERE
print(f.read())
f.write("ABC")
f.close()   