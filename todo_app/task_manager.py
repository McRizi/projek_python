from task import Task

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
