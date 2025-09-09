file = open('youtube.txt','w')

# syntax of file handling 
try: # we perform operation on file in try block
    file.write("chai aur code")
finally:  # always close open file , so we use finally to close file after perform task
    file.close()



# syntax two
# we use this syntax because it automatically close file after operation done

with open('youtube.txt','w') as file :
    file.write("chai our code")