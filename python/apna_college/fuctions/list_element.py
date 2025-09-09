def print_lst(lst,idx = 0):
    if(idx == len(lst)):
        return
    print(lst[idx])
    print_lst(lst,idx + 1)

fruites = ["mango", "apple"]
print_lst(fruites)