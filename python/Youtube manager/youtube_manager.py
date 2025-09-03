import json



def load_data():
    try:
        with open('youtube.txt' , 'r') as file :
            test = json.load(file)
            return test
    except FileNotFoundError: 
        return []
    
def save_data(videos):
    with open('youtube.txt','w') as file :
        json.dump(videos , file)

def list_videos(videos):
    #  print("*"*70 ,'\n') 
     for index,video in enumerate(videos , start=1):
        print(f"\n{index}. {video['name']}  Duration: {video['duration']}")
     print("\n")


def update_videos(videos):
    load_data()
    index=int(input('Enter Index to be updated: '))
    if 1<=index<=len(videos):
        name=input("Enter New title: ")
        time=input("Enter Duration: ")
        videos[index-1]={'name':name , 'duration': time}
        save_data(videos)
    else:
        print("invlid Index\n")


def delete_videos(videos):
   load_data()
   index= int(input("Enter your index: "))
   if 1<=index<=len(videos):
       del videos[index-1]
       save_data(videos)
   else:
       print("Invalid index selected\n")



def add_videos(videos):
   name = input("Enter Video Title: ")
   time = input("\nEnter Video Duration: ")
   videos.append({'name': name , 'duration': time})
   save_data(videos)


def main():
    videos= load_data()

    while True:
        print("\nWelcome to Youtube Manager | Please Enter Your Choice \n")
        print("1.List Videos\n  2.Add Videos\n  3.Update Videos\n  4.Delete Video \n  5.exit")
        choice = int(input("Enter Your Choice: "))
        match choice :
            case 1 : list_videos(videos)
            case 2 : add_videos(videos)
            case 3 : update_videos(videos)
            case 4 : delete_videos(videos)
            case 5 : break
            case _ : print("Invalid Choice")
if __name__ == "__main__" :
    main()

