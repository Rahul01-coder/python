info = {
    "key" : "value",
    "name": "Arjun",
    "learning": "coding",
    "age": 19,
    "subject": ["python","c","java"],
    "topic" : ("dic","set")
}
# print(info)
# print(info["name"])
# print(info["learning"])
# print(info["age"])
# print(info["topic"])
# print(info["subject"])
# info["name"]= "Rahul"
# info["surname"] = "Kumawat"
# print(info)



# nestead dictionary
student = {"name": "Rahul kumar",
       "subject": {
           "phy":98,
           "chem":97,
           "math":95
       }
}
# print(student["name"])
# print(student["subject"]["math"])
# print(student.keys())  # return all keys of dictionary
# print(list(student.keys()))# for type casting
# print(len(student)) #use for get length of string
# print(student.values()) # return all values of dictionary
# print(list(student.values())) # return all values of dictionary
# print(student.items())
# pairs = list(student.items())
# print(pairs[0])

#there are ways to get values ,  second method is best for use
# print("before")
# print(student["name"]) # isame agar galat value enter karenge to error aa jayega or usake aage ka code exicute nahi hooga
# print(student.get("name")) # isame aagar galat key value enter karenge to ye output me none return karega
# print(student["name2"]) # isame agar galat value enter karenge to error aa jayega or usake aage ka code exicute nahi hooga
# print(student.get("name2")) # isame aagar galat key value enter karenge to ye output me none return karega
# print("after")

student.update({"city":"delhi"})
new_dic = {"age":19}
student.update(new_dic)
print(student)