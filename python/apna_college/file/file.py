# f = open("file path / file name ", "file mode")
# f.close()  # use for close the file 



# for read a file 

# data = f.read()  # for read the file   # above line open file data for read only
# f = open("/Users/rahulkumawat/Documents/code/python/apna_college/file/demo.txt","r")
# # data = f.read()  # it read entire data of file 
# # print(data)
# # print(type(data))
# line1 = f.readline() # it read line by line , it read first line
# print(line1)
# line2 = f.readline() # it read line by line , it read second line
# print(line2)
# f.close()



# for write in a file 

# there a two method to write data in a file 
#      ->  'w' = this method overwrite data in file 
#     ->   'a' = this method append data means add data at the end of the file do not overwrite data
# if file not available in folder then this both two method auto matically create that file in directory


# for 'w' -> mode
# f = open("/Users/rahulkumawat/Documents/code/python/apna_college/file/demo.txt","w")

# for 'a' -> append mode
f = open("/Users/rahulkumawat/Documents/code/python/apna_college/file/demo.txt","a")
f.write("\n today i am learning python")
f.close()