
def view_tasks():
    file = open("simple.txt", "r")
    content = file.read()
    print(f"this is the content you have is your file \n {content}")


def add_task():
    file = open("simple.txt", "a")
    content =input("enter waht do you want to add") 
    file.write(content + "\n")
    file.close()
    with open("simple.txt") as file:
        print(file.read())
    


def remove_task():
    file = open("simple.txt", "r")
    content = file.read()
    print(f"this is the content you have is your file \n {content}")


for i in range (100):
    choice = int(input("press 1 to View tasks \n press 2 to Add task \n press 3 to Remove task  \n press 4 to Exit"))
    if choice == 1:
        view_tasks()
    elif choice == 2:
        add_task()
    elif choice == 3:
        remove_task()
    elif choice == 4:
        break
    else :
        print("invade oparation")