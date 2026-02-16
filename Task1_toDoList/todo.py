tasks = []

def my_tasks():
    while True:
        print("\n-- TO-DO LIST --")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            task = input("Enter the task: ")
            tasks.append(task)
            print("✅ Task added successfully!")

        elif choice == '2':
            if len(tasks) == 0:
                print("⚠️ No tasks available")
            else:
                print("📋 Your Tasks:")
                for i, t in enumerate(tasks, 1):
                    print(f"{i}. {t}")

        elif choice == '3':
            if len(tasks) == 0:
                print("⚠️ No tasks to delete")
            else:
                num = int(input("Enter task number to delete: "))
                if 0 < num <= len(tasks):
                    removed = tasks.pop(num-1)
                    print(f"❌ Task deleted: {removed}")
                else:
                    print("⚠️ Invalid task number!")

        elif choice == '4':
            print("👋 Exiting program. Bye!")
            break
        else:
            print("❌ Invalid choice. Try again!")

my_tasks()