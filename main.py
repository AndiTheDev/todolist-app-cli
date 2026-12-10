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
        with open(self.filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.tasks = [Task.from_dict(d) for d in data]

    # Complete
    # def complete(self, id: int):
    #     if not self.tasks:
    #         print("No tasks yet.")
    #         return
    #     for task in self.tasks:
    #         if task.id == id:
    #             task.done = True
    #             # self.save(task)/
    #             print(task.to_dict())
                
    # Delete
    def delete(self, id: int):
        if not self.tasks:
            print("No tasks yet.")
            return
        self.tasks = [t for t in self.tasks if t.id != id]
        self.save()

    # List_all
    def list_all(self):
        if not self.tasks:
            print("No tasks yet.")
            return
        for task in self.tasks:
            mark = "x" if task.done else " "
            print(f"[{mark}] {task.id}, {task.title}")


# tasks = load()
# print(tasks)
# tasks.append({"id": 1, "title": "Study Python", "done": False})
# save(tasks)

todo = TodoList()
# todo.add("Study Python")
# todo.add("Finish todolist-app")
# todo.list_all()
# todo.delete(2)