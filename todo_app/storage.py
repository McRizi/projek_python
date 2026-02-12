import json
from task import Task
from user import User

class Storage:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def save_to_file(self, user):
        data = {
            "name": user.name,
            "tasks": [
                {"title": t.title, "completed": t.completed, "deadline": t.deadline}
                for t in user.tasks
            ]
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_from_file(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                user = User(data["name"])
                for t in data["tasks"]:
                    task = Task(t["title"], t["deadline"])
                    if t["completed"]:
                        task.mark_completed()
                    user.add_task(task)
                return user
        except FileNotFoundError:
            name = input("Masukkan nama pengguna: ")
            return User(name)
