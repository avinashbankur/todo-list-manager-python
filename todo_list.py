class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.status = "Pending"
    
    def display(self):
        print()
        print(f"TASK ID    - {self.task_id}")
        print(f"TITLE      - {self.title}")
        print(f"DESCRIPTON - {self.description}")
        print(f"STATUS     - {self.status}")
    
    def mark_completed(self):
        self.status = "Completed"

class TodoManager:
    def __init__(self):
        self.tasks = []
    
    def add_task(self):
        if not self.tasks:
            task_id = 1
        else:
            task_id = self.tasks[-1].task_id + 1

        title = input("Enter the title: ")
        description = input("Enter the description of the task: ")
        task = Task(task_id,title,description)
        self.tasks.append(task)

    def view_task(self):
        if not self.tasks:
            print("No tasks available.")
        else:
            for task in self.tasks:
                task.display()
    
    def search_task(self):
        id = int(input("Enter the task id to search: "))
        for i in self.tasks:
            if i.task_id == id:
                i.display()
                print()
                return i           
    
    def update_task(self):
        task = self.search_task()
        if task:
            title = input("Enter the new title: ")
            description = input("Enter new description: ")
            task.title = title
            task.description = description
            print("Task has been updated successfully")
    
    def delete_task(self):
        task = self.search_task()
        if task:
            self.tasks.remove(task)
            print("Task removed successfully")
        

    def mark(self):
        task = self.search_task()
        if task:
            task.mark_completed()    

def main():
    manager = TodoManager()
    while True:
        print("1. Add Task")
        print("2. View Task")
        print("3. Search Task")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Mark Complete")
        print("7. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            manager.add_task()
        elif choice == "2":
            manager.view_task()
        elif choice == "3":
            manager.search_task()
        elif choice == "4":
            manager.update_task()
        elif choice == "5":
            manager.delete_task()
        elif choice == "6":
            manager.mark()
        elif choice == "7":
                return

main()
