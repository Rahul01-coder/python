email = input("Enter the email :") #for enter the email g@g.in
k = 0 # for space count in email
j = 0 # use for detect upper case of alpha
d = 0 # use for cheack presence of other character in email

#condition for cheack email
if len(email) > 5:   # this condition cheack minimum lenght of email
    if email[0].isalpha():  # cheack condition for first letter of email is alpha
        if ("@"in email) and (email.count("@")==1):  # cheack condition for "@" in mail
            if(email[-4]== ".") ^ (email[-3]== "."):  # cheack condition for "." in mail
                for i in email: # for itrate the email
                    if i.isspace(): # cheack space in between email
                        k = 1
                    elif i.isalpha(): # cheack all letter of email is alpha or not 
                        if i.isupper(): # cheack any peresence of upper case alpha in email
                            j = 1
                    elif i.isdigit():
                        continue
                    elif i == "_" or i == "." or i == "@":
                        continue
                    else:
                        d = 1
                if k == 1 or j == 1 or d == 1:  # if space is present or upper case is present or unvalid character is present the invalid email
                    print("Invalid Email ID !!! 5")
                else:
                    print("Valid Email ID ")

            else:
                print("Invalid Email ID !!! 4")
        else:
            print("Invalid Email ID !!! 3")
    else:
        print("Invalid Email ID !!!  2")
else:
    print("Invalid Email ID !!!!  1")
