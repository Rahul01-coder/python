questions = [
    [" In what year did the Great October Socialist Revolution take place?", "1917", "1923", "1914",  "1920",1],

    ["What is the largest lake in the world?", "Caspian Sea\t","Baikal\t","Lake Superior\t","Ontario\t",2],

    ["Which planet in the solar system is known as the “Red Planet”?", "Venus\t","Earth\t","Mars\t","Jupiter\t",3],

    ["Who wrote the novel “War and Peace”?", "Anton Chekhov\t","Fyodor Dostoevsky\t","Leo Tolstoy\t","Ivan Turgenev\t",3],

    ["What is the capital of Japan?", "Beijing\t","Tokyo\t","Seoul\t","Bangkok\t",2],

    ["Which river is the longest in the world?", "Amazon\t","Mississippi\t","Nile\t","Yangtze\t",3],

    ["What gas is used to extinguish fires?", "Oxygen\t","Nitrogen\t","Carbon dioxide\t","Hydrogen",2],

    ["What animal is the national symbol of Australia?", "Kangaroo\t","Koala\t"",Emu\t","Crocodile\t",1],

    ["Which of the following planets is not a gas giant?", "Mars\t","Jupiter\t","Saturn\t","Uranus\t",1],

    ["What is the name of the process by which plants convert sunlight into energy?","Respiration","Photosynthesis","Oxidation","Evolution",4],

    ["What chemical element is designated as “Hg”?","Silver","Tin","Copper","Mercury",4],

    ["In what year was the first international modern Olympiad held?","1896","1900","1912","1924",1],

    [" For which of these disciplines Nobel Prize is awarded?","Physics, Chemistry","Physiology","Medicine","All of the above",4],

    ["Entomology is the science that studies:","Behavior of human beings","Insects","The origin and history of technical and scientific terms","The formation of rocks",2],

    ["Hitler's party is known as:","Labour Party","Nazi Party","Ku-Klux-Klan","Democratic Party",2],
]

levels = [1000,3000,5000,10000,20000,40000,80000,160000,320000,640000,1250000,2500000,5000000,10000000,20000000]

name = input("Enter your name : ")

print(f"\n \n {name} Aapka KBC me swagat hai 🙏 :")

for i in range (0,len(questions)):
    question = questions[i]

    # logic of question answer with mcq
    print(f"\n \n Qution {i +1} for rs. {levels[i]}")
    print(f"a. {question[1]}    b. {question[2]}")
    print(f"c. {question[3]}    d.  {question[4]}")

     
    reply = int(input("\n Enter the Answer (1 - 4) and Enter 0 for quit :"))

# logic for quit the game
    if(reply == 0):
        money = levels[i - 1]
        break

# logic for correct answer
    if(reply == question[-1]):
        print(f"\n correct answer 👍 congratulation you have won rs. {levels[i]}")

# logic of total money win by player
        if(i == 4):
            money = 10000
        elif(i == 9):
            money = 320000
        elif(i == 14):
            money == 20000000
    else:
        print("Wrong answer : ")
        break

print(f"\n \n Congratulation {name} you won today in KBC INR {money}")