#youtube manager app

import json  # use json for the videos in the json format

def load_data():
    try:
        with open('youtube.txt','r') as file:
            return json.load(file)  # load method use to enter data in file in json format
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos,file)  # dump method use to save data in file , it required 2 parameter first 'data' second 'location' where to save the data

def list_all_videos(videos):
    print('\n') # for new line
    print("*" * 70) # print start 70 time for decoration purpose
    for index, video in enumerate(videos, start=1):
        print(f"{index}.  Video_name: {video['name']}, Duration: {video['Time']}") # for to print data of file 
    print('\n') # for new line
    print("*" * 70) # print start 70 time for decoration purpose
    

def add_videos(videos):
    name = input("Enter video name :") #use for take video input
    time = input("Enter video time :") # use for take lenght
    videos.append({'name':name,'Time':time}) # append video in format of name:video_name , time:29min
    save_data_helper(videos)
    

def update_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter Index number :"))
    if 1 <= index <= len(videos):
        name = input("Enter video name :")
        time = input("Enter video name :")
        videos[-1] = {'name':name, 'Time':time}
        save_data_helper(videos)
    else:
        print("Invalid Index number :")
        

def delete_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter the index number for delete the video :"))
    
    if 1 <= index <= len(videos):
        del videos[index - 1]
        save_data_helper(videos)
    else:
        print("Invalid Index is selected :")

def main():

    videos = load_data()
    while True:
        print("\n Youtube Manager | Choose an option ")
        print("1. List a all youtube video ")
        print("2. Add a youtube video ")
        print("3. Update a youtube video ")
        print("4. Delete a youtube video ")
        print("5. Exit the app ")
        choice = input("Enter your choice :")
        print(videos) # cheack what is store in video list


        match choice:
            case '1' :
                list_all_videos(videos)
            case '2' :
                add_videos(videos)
            case '3' :
                update_videos(videos)
            case '4' :
                delete_videos(videos)
            case '5' :
                break
            case _:   # using _ we handle for all another input excepting above inputs
                print("Invalid Choice :")
                

if __name__ == "__main__":
    main()