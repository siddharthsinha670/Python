
import json

def load_data():
    try:
        with open("youtube.txt","r") as file:
            test = json.load(file)
            # print(type(test))
            return test 
    except FileNotFoundError:
        return[1,2]
        
def save_data_helper(videos):
    with open("youtube.txt","w") as file:
        json.dump(videos,file)

def list_all_videos(videos):
    for vid in videos:
        print(f"{vid}. ")

def add_videos(videos):
    Name = input("Enter video name :")
    Time = input("Enter video time :")
    videos.append({"Name": Name, "Time" : Time})
    save_data_helper(videos)


def update_videos(videos):
    pass

def delete_videos(videos):
    pass

def main():
    videos = load_data()

    while True:
        print("\n Youtube Manager | Choose an option")
        print("1. List all youtube videos")
        print("2. Add a youtube video")
        print("3. Update a youtube video details")
        print("4. Delete a youtube video")
        print("5. Exit the app")
        choice = input("Enter your  choice :")
        # print(videos)

        match choice:
            case "1":
                list_all_videos(videos)
            case "2":
                add_videos(videos)
            case "3":
                update_videos(videos)
            case "4":
                delete_videos(videos)
            case "5":
                break
            case _:  #_ isko default bolte hai. baki language me keyword hota hai default ka lekin pyhton me iska use krte hai
                print("Invlaid Choice")

if __name__ == "__main__": #dunder bolte hai isko (__name__)
    main() 