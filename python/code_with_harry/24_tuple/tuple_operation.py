countries = ("India", "Russia", "usa","England","Germany")
print(countries)

temp = list(countries)

temp.append("Fransh")
print("After Append",temp)
temp.pop(4)
print("Ater pop",temp)
temp.insert(3,"china")
print("After insert",temp)
temp[2] = "Bhutan" 

countries = tuple(temp)
print("modify tuple : \t \t",countries)

#count Method
#index Method  tup.index(3,4,8)  3 = element , 4 = start element , 8 = end element
#len()
