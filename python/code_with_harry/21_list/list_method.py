# Append Method in list
# lst = [1,2,3,4,5]
# print(lst)
# # lst.append(7) # add element to the list
# print(lst)

# sort Method
# l = [12,45,2,6,4,8,1]
# print(l)
# l.sort()  # sort the list
# print(l)
# l.sort(reverse = True) # reverse sort the list
# print(l)
# l.sort(reverse = False) # reverse sort false
# print(l)


# reverse mathod

# l = [12,45,2,6,4,8,1]
# print(l)
# l.reverse()  # it reverse our original string
# print(l)


# index method

# l = [12,45,2,6,4,8,1]
# print(l)
# print(l.index(1))  # give the index of 1 , first time '1' aayega usaki index dega


# count Method
# l = [12,45,2,6,4,12,8,1,12]
# print(l)
# print(l.count(12))  # count karega 12 kitni bar aa rha hai

# copy method
# l = [12,45,2,6,4,8,1]
# # m=l
# # m[0]=0
# # print(l) # l list also change because m is other name of l list

# m=l.copy()
# m[0]=0
# print(l) # now l list is not modify because m is copy list of l



# inseret Method
# l = [12,45,2,6,4,8,1]
# print(l)
# l.insert(3,7654584) # specific index per koi number insert kar dega
# print(l)


# extend Method
# l = [12,45,2,6,4,8,1]
# print(l)
# m = [213,569,600,545]
# l.extend(m)  # l list ke andar 'm' list ko add kat do
# print(l)


# concatneting list

l = [12,45,2,6,4,8,1]
m = [123,574,786,300]
k = l + m # it add both list and create new one without change in original list
print(k)