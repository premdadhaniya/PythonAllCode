info = {
    "Name": "Prem",
    "Age": 18,
    "Price": 69.96,
    "IsAdult": True,
    "Subjects":["Python","C","HTML"],
    "Topics":("Dict","Set")
}
print(info)
print(info["Name"])
print(info["Age"])
print(info["Subjects"])
print(info["Topics"])

#FOR CHANGING SPECIFIC VALUE
info["Name"]="PD"

#WE CAN ADD NEW KEY TO DICTIONARY
#ADDED VALUE WILL BE AT LAST

info["Surname"]="Dadhaniya"
print(info)