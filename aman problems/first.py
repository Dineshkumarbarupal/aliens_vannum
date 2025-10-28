# tasks=[]

# def menu():
#     print("1: View Tasks")
#     print("2: Add Tasks")
#     print("3: Delete Tasks")
#     print("4: Exit")

# while True:
#     menu()
#     choice = int(input("Enter Choice: "))
#     if choice == 1:
#         print("\nYour tasks")
#         if not tasks:
#          print("No tasks yet."+"\n")
#         else:
#            for i, task in enumerate(tasks, start=1):
#               print(f"{i}.{task}"+"\n")

#     elif choice == 2:
#        new_task = input("Add task: ")
#        tasks.append(new_task)
#        print("Task added"+"\n")
    
#     elif choice == 3:
#        del_task = int(input("Enter task number: "))
#        tasks.pop(del_task)
#        print("Task removed")

#     elif choice == 4:
#        print("Goodbye!!")
#        break

#     else:
#         print("invalid choice")


x = 8.9

print(int(x))