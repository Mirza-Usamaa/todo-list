todo = []

while True:
    print("Press 1 of you want to view your To-Do List:")
    print("Press 2 of you want to delete any To-Do from your List:")
    choice=int(input("Enter the number what you want to do:"))
    if choice==1:
        user = input(f"Enter task: ")
        todo.append(user)
        print("Your To-Do List:")
        for i in range(len(todo)):
            print(f"{i+1}. {todo[i]}")
    elif choice==2:
        print("Your To-Do List:")
        for i in range(len(todo)):
            print(f"{i+1}. {todo[i]}")
        remove_list=int(input("Type number of To-Do you want to delete: "))
        todo.pop(remove_list -1)
        print("Deleted successfully!")
