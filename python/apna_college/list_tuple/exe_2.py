# check the give list is palindrome or note


palindrome = [1,2,3,2,1]

demo_list = palindrome.copy()
# print(demo_list)

demo_list.reverse()
# print(demo_list)

if (demo_list == palindrome):
    print("Given list is palindrom ")
else:
    print("Given list is not palindrom ")
    