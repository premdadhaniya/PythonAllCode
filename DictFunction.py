info = {
    "Name": "Prem",
    "Age": 18,
    "Price": 69.96,
    "IsAdult": True,
    "Subjects":["Python","C","HTML"],
    "Topics":("Dict","Set")
}
#GIVES all KEYS
print(info.keys())
#GIVES all VALUE
print(info.values())
#Gives all key:value
print(info.items()) 
#Returns value by writing key
print(info.get("name"))
#UPDATE THE PRESENT DICT
info.update({"city":"delhi"})
print(info)