import sqlite3

con = sqlite3.connect("youtube_videos.db")
cursor = con.cursor()
cursor.execute(
'''CREATE TABLE if NOT EXISTS videos(
id INTEGER PRIMARY KEY,
name TEXT NOT NULL,
time TEXT NOT NULL
)
'''
)

def list_videos():
    cursor.execute("SELECT * FROM videos")
    rows = cursor.fetchall()
    if not rows:
        print("\nEmpty List")
    else:
          print("\n")
          for row in rows:
               print(row)

def add_videos(name,time) :
    cursor.execute("INSERT INTO videos (name , time) VALUES (?,?)" , (name,time))
    print(f"inserted Video {name} of Duration {time} successfully")
    con.commit()

def delete_videos(video_id):
    cursor.execute("DELETE FROM videos WHERE ID = ?", (video_id ,))
    con.commit()

def update_videos(video_id , new_name, new_time):
    cursor.execute("UPDATE videos SET name = ? , time = ? WHERE ID = ?", (new_name,new_time,video_id))
    con.commit()

def main():
    while True:
        print("\n Welcome to Youtube Manager | Enter your choice \n")
        print("1. List All Videos")
        print("2. Add Videos")
        print("3. Update Videos")
        print("4. Delete Videos")
        print("5. Exit")
        choice = int(input("\n Enter Your Choice: "))
        if choice == 1:
            list_videos()
        elif choice == 2:
            name=input("Enter Video Name: ")
            time = input("Enter Video Duration: ")
            add_videos(name,time)
        elif choice ==3:
            video_id = int(input("Enter Video ID to be updated: "))
            name= input("Enter New Video Title: ")
            time=input("Enter Duration: ")
            update_videos(video_id,name,time)
        elif choice == 4:
            video_id= int(input("Enter Id to be deleted: "))
            delete_videos(video_id)
        elif choice == 5:
            print ("\n Thanks for using")
            break
        else :
            print("\nEnter a Valid Choice")
    con.close()
if __name__=="__main__":
     main()