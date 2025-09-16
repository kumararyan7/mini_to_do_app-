if __name__ == "__main__":
    app = TodoApp()

    while True :
        print ("\n 1. Add task\n2. List Task\n3. Mark Done\n4. Exit")
        choice = input("Enter the choice:")

        if choice =="1":
            task = input("Enter the task:")
            app.add_task(task)

        elif choice =="2":
            app.list_tasks()
        elif choice =="3":
            idx = int(input("Enter task number:"))-1
            app.mark_done(idx)
        elif choice == "4":
            break 