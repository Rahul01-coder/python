import time

Name = input("Enter your Name :")

recenttime = time.strftime('%H %M %S')
print('Recent Time: \t',recenttime)
Recenttime = int(time.strftime('%H'))

if(4<= Recenttime <12):
    print("Good Morning",Name.capitalize())
elif(12 <= Recenttime <16 ):
    print('Good Afternoon',Name.capitalize())
elif(16 <= Recenttime < 18):
    print('Good Evening',Name.capitalize)
else:
    print('Good Night',Name.capitalize())



