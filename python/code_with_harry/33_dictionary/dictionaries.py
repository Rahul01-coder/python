# dic = {
#     'Rahul' : 'Human being',
#     'spoon' : 'object'
# }

# print(dic["Rahul"])

# emp_id = {
#     12 : "Rahul",
#     34 : "tufaan",
#     56 : "Raftaar",
#     89 : "Velocity",
#     62 : "krishna"
#     }
# print(emp_id[89])

info = {'name':'Rahul','age':19,'eligiblity':True}
# print(info)

# print(info['name']) # if key not available in dictionary then show error
# print(info.get('name')) # if key not available in dictionary then show none value

# print(info['name2']) # if key not available in dictionary then show error
# print(info.get('name2')) # if key not available in dictionary then show none value

# print(info.keys()) # print all key which are available in dictionary

# for key in info.keys():
#     print(info[key])
#     print(f"the value corresponding to the key {key} is {info[key]} \n")

print(info.items()) # print key and there value
for key , value in info.items():
    print(f"the value corresponding to the key {key} is {value} \n")
