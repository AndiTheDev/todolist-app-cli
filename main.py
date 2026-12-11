import json, os

class Task:
    def __init__(self, id: int, title: str, done: bool = False):
        self.id = id
        self.title = title
        self.done = done

    # Instance method: turns this Task into a dict
    def to_dict(self) -> dict:
        return {"id": self.id, "title": self.title, "done": self.done}

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(data["id"], data["title"], data["done"])


class TodoList:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load()

    def _next_id(self) -> int:
        return max((t.id for t in self.tasks), default=0) + 1

    # Add
    def add(self, title: str) -> Task:
        task = Task(self._next_id(), title)
        self.tasks.append(task)
        self.save()
        print("Task added.")
        return task

    # Save
    def save(self):
        data = [t.to_dict() for t in self.tasks]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    # Load
    def load(self):
        if not os.path.exists(self.filename):
            self.tasks = []
            return
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.tasks = [Task.from_dict(d) for d in data]
        except (json.JSONDecodeError, KeyError):
            print("Warning: tasks.json is corrupted. Starting with an empty list.")
            self.tasks == []

    # Complete
    def complete(self, id: int):
        for task in self.tasks:
            if task.id == id:
                task.done = True
                self.save()
                print(f"Task {id} marked as done.")
                return
        print(f"Task {id} not found.")
            

                
    # Delete
    def delete(self, id: int):
        before = len(self.tasks)
        self.tasks = [t for t in self.tasks if t.id != id]
        if len(self.tasks) == before:
            print(f"Task {id} not found.")
            return
        self.save()
        print(f"Task {id} deleted.")

    # List_all
    def list_all(self):
        if not self.tasks:
            print("No tasks yet.")
            return
        for task in self.tasks:
            mark = "x" if task.done else " "
            print(f"[{mark}] {task.id}. {task.title}")

def main():
    todo = TodoList()
    print("==== WELCOME TO TODOLIST-APP ====")
    
    while True:
        print("\n1. Add task")
        print("2. Delete task")
        print("3. Complete task")
        print("4. Show all tasks")
        print("q. Quit")
        choice = input("Enter the options: ").strip().lower()

        try:
            if choice == "1":
                title = input("Write your task: ").strip()
                if not title:
                    print("Task title can't be empty")
                    continue
                todo.add(title)
            elif choice == "2":
                todo.delete(int(input("Enter the ID: ")))
            elif choice == "3":
                todo.complete(int(input("Enter the ID: ")))
            elif choice == "4":
                todo.list_all()
            elif choice in ("q", "quit"):
                print("Good bye")
                break
            else:
                print("Invalid option.")
        except ValueError:
            print("Invalid number.")

if __name__ == "__main__":
    main()
