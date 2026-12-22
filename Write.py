#WRITE MODE DELETES THE EXISTING DATA AND
#ADDS WHAT IS WRITTEN IN F.WRITE()
f=open("demo.txt","w")
f.write("I Am Prem Dadhaiya 123")
f.close()

#APPEND MODE ADDS AT THE LAST OF THE 
#EXISTING FILE
f=open("demo.txt","a")
#These joints directly without any space to existing data
f.write("And I want to just live for travelling")

#for next line i have to start with/n
f.write("\nJust Like Bunny ")
f.close()