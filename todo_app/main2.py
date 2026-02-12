import json

class Task:
    def __init__(self, title, deadline=None):
        self.title = title
        self.completed = False
        self.deadline = deadline

    def mark_completed(self):
        self.completed = True

    def __str__(self):
        status = "✔️" if self.completed else "❌"
        deadline_info = f" (Deadline: {self.deadline})" if self.deadline else ""
        return f"{self.title}{deadline_info} [{status}]"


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


class Storage:
    def __init__(self, filename="tasks2.json"):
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
            print("2. Hapus Tugas")
            print("3. Tandai Selesai")
            print("4. Lihat Tugas")
            print("5. Simpan & Keluar")

            choice = input("Pilih menu: ")
            if choice == "1":
                title = input("Judul tugas: ")
                deadline = input("Deadline (opsional, tekan Enter jika tidak ada): ")
                deadline = deadline if deadline else None
                self.user.add_task(Task(title, deadline))
            elif choice == "2":
                self.show_tasks()
                idx = int(input("Index tugas yang dihapus: "))
                self.user.remove_task(idx)
            elif choice == "3":
                self.show_tasks()
                idx = int(input("Index tugas yang selesai: "))
                self.user.tasks[idx].mark_completed()
            elif choice == "4":
                self.show_tasks()
            elif choice == "5":
                self.storage.save_to_file(self.user)
                print("Data tersimpan. Keluar aplikasi.")
                break
            else:
                print("Pilihan tidak valid.")


def main():
    storage = Storage()
    user = storage.load_from_file()
    manager = TaskManager(user, storage)
    manager.run()


if __name__ == "__main__":
    main()
