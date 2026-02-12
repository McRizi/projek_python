import json
from abc import ABC, abstractmethod

# -----------------------------
# Abstraction: BaseStorage (abstract class)
# -----------------------------
class BaseStorage(ABC):
    @abstractmethod
    def save_to_file(self, user):
        pass

    @abstractmethod
    def load_from_file(self):
        pass


# -----------------------------
# Encapsulation: Task class
# -----------------------------
class Task:
    def __init__(self, title, deadline=None):
        self.__title = title          # private attribute
        self.__completed = False      # private attribute
        self.__deadline = deadline

    def mark_completed(self):
        self.__completed = True

    def is_completed(self):
        return self.__completed

    def get_title(self):
        return self.__title

    def get_deadline(self):
        return self.__deadline

    def __str__(self):
        status = "✔️" if self.__completed else "❌"
        deadline_info = f" (Deadline: {self.__deadline})" if self.__deadline else ""
        return f"{self.__title}{deadline_info} [{status}]"


# -----------------------------
# Inheritance + Polymorphism
# -----------------------------
class PriorityTask(Task):
    def __init__(self, title, deadline=None, priority="Normal"):
        super().__init__(title, deadline)
        self.priority = priority

    # Polymorphism: override __str__
    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} <Priority: {self.priority}>"


class RecurringTask(Task):
    def __init__(self, title, deadline=None, interval="Daily"):
        super().__init__(title, deadline)
        self.interval = interval

    # Polymorphism: override __str__
    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} <Repeats: {self.interval}>"


# -----------------------------
# User class
# -----------------------------
class User:
    def __init__(self, name):
        self.name = name
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def get_tasks(self):
        return self.tasks


# -----------------------------
# Concrete Storage (Inheritance from BaseStorage)
# -----------------------------
class JsonStorage(BaseStorage):
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def save_to_file(self, user):
        data = {
            "name": user.name,
            "tasks": [
                {
                    "title": t.get_title(),
                    "completed": t.is_completed(),
                    "deadline": t.get_deadline(),
                    "type": t.__class__.__name__,
                    "extra": getattr(t, "priority", getattr(t, "interval", None))
                }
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
                    if t["type"] == "PriorityTask":
                        task = PriorityTask(t["title"], t["deadline"], t["extra"])
                    elif t["type"] == "RecurringTask":
                        task = RecurringTask(t["title"], t["deadline"], t["extra"])
                    else:
                        task = Task(t["title"], t["deadline"])
                    if t["completed"]:
                        task.mark_completed()
                    user.add_task(task)
                return user
        except FileNotFoundError:
            name = input("Masukkan nama pengguna: ")
            return User(name)


# -----------------------------
# TaskManager
# -----------------------------
class TaskManager:
    def __init__(self, user, storage):
        self.user = user
        self.storage = storage

    def show_tasks(self):
        if not self.user.tasks:
            print("Belum ada tugas.")
        else:
            for i, task in enumerate(self.user.tasks):
                print(f"{i}. {task}")

    def run(self):
        while True:
            print("\nMenu:")
            print("1. Tambah Tugas")
            print("2. Tambah Priority Task")
            print("3. Tambah Recurring Task")
            print("4. Hapus Tugas")
            print("5. Tandai Selesai")
            print("6. Lihat Tugas")
            print("7. Simpan & Keluar")

            choice = input("Pilih menu: ")
            if choice == "1":
                title = input("Judul tugas: ")
                deadline = input("Deadline (opsional): ") or None
                self.user.add_task(Task(title, deadline))
            elif choice == "2":
                title = input("Judul tugas: ")
                deadline = input("Deadline (opsional): ") or None
                priority = input("Priority (Low/Normal/High): ")
                self.user.add_task(PriorityTask(title, deadline, priority))
            elif choice == "3":
                title = input("Judul tugas: ")
                deadline = input("Deadline (opsional): ") or None
                interval = input("Interval (Daily/Weekly/Monthly): ")
                self.user.add_task(RecurringTask(title, deadline, interval))
            elif choice == "4":
                self.show_tasks()
                idx = int(input("Index tugas yang dihapus: "))
                self.user.remove_task(idx)
            elif choice == "5":
                self.show_tasks()
                idx = int(input("Index tugas yang selesai: "))
                self.user.tasks[idx].mark_completed()
            elif choice == "6":
                self.show_tasks()
            elif choice == "7":
                self.storage.save_to_file(self.user)
                print("Data tersimpan. Keluar aplikasi.")
                break
            else:
                print("Pilihan tidak valid.")


# -----------------------------
# Main Program
# -----------------------------
def main():
    storage = JsonStorage()
    user = storage.load_from_file()
    manager = TaskManager(user, storage)
    manager.run()

if __name__ == "__main__":
    main()
