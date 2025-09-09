email = input("Enter the email: ")  # e.g., "g@g.in"

k = 0  # Count spaces
j = 0  # Detect uppercase characters
d = 0  # Detect invalid characters

# Condition to check email validity
if len(email) > 5:  # Check minimum length of email
    if email[0].isalpha():  # First letter should be alphabet
        if ("@" in email and email.count("@") == 1):  # Ensure only one "@"
            if email[-4] == "." ^ email[-3] == ".":  # Ensure "." at correct position
                for i in email:  # Iterate through email characters
                    if i.isspace():  # Check for spaces
                        k = 1
                    elif i.isalpha():  # Check if it's a letter
                        if i.isupper():  # Check if it's uppercase
                            j = 1
                    elif i.isdigit():  # Allow numbers
                        continue
                    elif i in "_@.":  # Allow underscore, "@" and "."
                        continue
                    else:
                        d = 1  # If other characters are present, mark as invalid
                
                if k == 1 or j == 1 or d == 1:  # If space, uppercase, or invalid character is found
                    print("Invalid Email ID!")
                else:
                    print("Valid Email ID!")

            else:
                print("Invalid Email ID! (Incorrect position of '.')")
        else:
            print("Invalid Email ID! (Incorrect '@' usage)")
    else:
        print("Invalid Email ID! (First character should be a letter)")
else:
    print("Invalid Email ID! (Too short)")
