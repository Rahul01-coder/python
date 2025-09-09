# in with syntax it automatically close the flie 
# it is best syntax for the file I/O opretions 

# with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/demo.txt", "r") as f:
#     data = f.read()
#     print(data)

# with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/demo.txt", "a") as f:
#     f.write("\n Ram Ram Bhai Sariyannnnn 🙏")

with open("/Users/rahulkumawat/Documents/code/python/apna_college/file/sample.txt","x") as f:
    f.write("hello;")