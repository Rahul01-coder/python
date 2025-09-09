# with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/practice.txt","w") as f:
#     f.write("Hi everyone \nwe are learning File I/O\nusing Java.\nI like programming in Java.")


# with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/practice.txt","r") as f:
#     data = f.read()

# new_data = data.replace("Java","Python")
# print(new_data)

# with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/practice.txt","w") as f:
#     f.write(new_data)




# check the word learning is present or not in the txt file
# word = "learning"
# with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/practice.txt","r") as f:
#     data = f.read()
#     if(data.find(word) != -1):
#         print("Found")
#     else:
#         print("Not Found")


# WAF to find in which line of the file does the word “learning”occur first.Print -1 if word not found.
def cheak_word():
    word = "learning"
    line_no = 1
    data = True
    with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/practice.txt","r") as f:
        while data: # it cheak word in the data
            data= f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1

    return -1

# cheak_word()
print(cheak_word())