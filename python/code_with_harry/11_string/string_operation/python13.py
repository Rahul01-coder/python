# string are immutable

a = "!!!Raftaar!!!"
print(len(a))
print(a)
print(a.upper())  # convert whole string in upper case
print(a.lower())  # convert whole string in lower case
print(a.rstrip("!")) # remove exclamatory sign,  string me se kuch letter remove kar sakta hai 
print(a.rstrip("a")) # string ke end se hii remove karega 
print(a.replace("Raftaar","Rahul")) # string ko replace kar dega

b = "!!!! Raftaar !!!! Rahul"
print(b.split())  # string ko list me convert kar deta hai

BlogHeading = "introduction tO jS"
print(BlogHeading.capitalize())  # ye first latter ko capital or baki sare letter ko small kar dega

str1 = "Welcome to the Console!!!"
print(str1)
print(len(str1))
print(len(str1.center(50)))  # center() string ko align kar deta hai jitni value hai utni space string ke aage add kar deda
str1 = "Welcome to the Console!!!"
print(str1.center(50, "."))  # We can also provide padding character. It will fill the rest of the fill characters provided by the user.

c = "Rahul Rahul Rahul Rahul Rahul"
print(c.count("Rahul"))  # string me word kitni bar repeat hota hai vo count kar deta hai

str1 = "Welcome to the Console!!!"
print(str1.endswith("!!!")) # string is letter se end hoti hai ya nahi true or false output aayea

str1 = "Welcome to the Console !!!"
print(str1.endswith("to", 4, 10))  #string 4 number se start hokar 10th number per "to" hai kya

str1 = "He's name is Dan. He is an honest man."
print(str1.find("is"))  # The find() method searches for the first occurrence of the given value and returns the index where it is present. If given value is absent from the string then return -1.

str1 = "He's name is Dan. Dan is an honest man."
print(str1.index("Dan")) # The index() method searches for the first occurrence of the given value and returns the index where it is present. If given value is absent from the string then raise an

str1 = "WelcomeToTheConsole"
print(str1.isalnum()) # The isalnum() method returns True only if the entire string only consists of A-Z, a-z, 0-9. If any other characters or punctuations are present, then it returns False.

str1 = "Welcome"
print(str1.isalpha()) # The isalnum() method returns True only if the entire string only consists of A-Z, a-z. If any other characters or punctuations or numbers(0-9) are present, then it returns False.

str1 = "hello world"
print(str1.islower()) #The islower() method returns True if all the characters in the string are lower case, else it returns False.

str1 = "We wish you a Merry Christmas"
print(str1.isprintable()) # The isprintable() method returns True if all the values within the given string are printable, if not, then return False.


# The isspace() method returns True only and only if the string contains white spaces, else returns False.
str1 = "        "       #using Spacebar
print(str1.isspace())
str2 = "        "       #using Tab
print(str2.isspace())

str1 = "World Health Organization" 
print(str1.istitle()) # The istitile() returns True only if the first letter of each word of the string is capitalized, else it returns False.
str2 = "To kill a Mocking bird"
print(str2.istitle())


str1 = "WORLD HEALTH ORGANIZATION" 
print(str1.isupper())  #The isupper() method returns True if all the characters in the string are upper case, else it returns False.


str1 = "Python is a Interpreted Language" 
print(str1.startswith("is"))
print(str1.startswith("Python")) # The endswith() method checks if the string starts with a given value. If yes then return True, else return False.

str1 = "Python is a Interpreted Language" 
print(str1.swapcase()) # The swapcase() method changes the character casing of the string. Upper case are converted to lower case and lower case to upper case.

str1 = "He's name is Dan. Dan is an honest man."
print(str1.title()) # The title() method capitalizes each letter of the word within the string.


