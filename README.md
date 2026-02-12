Baik, mari kita jelaskan **kode To-Do List OOP versi lengkap dengan 4 pilar OOP** tadi secara detail, bagian demi bagian.

---

## 1. **Import Library**
```python
import json
from abc import ABC, abstractmethod
```
- `json` → untuk menyimpan dan membaca data ke/dari file `tasks.json`.  
- `abc` (Abstract Base Class) → digunakan untuk membuat **abstraction** dengan class abstract.

---

## 2. **Abstraction: BaseStorage**
```python
class BaseStorage(ABC):
    @abstractmethod
    def save_to_file(self, user):
        pass

    @abstractmethod
    def load_from_file(self):
        pass
```
- `BaseStorage` adalah **abstract class**.  
- Method `save_to_file()` dan `load_from_file()` wajib diimplementasi oleh subclass.  
- Ini contoh **abstraction**: hanya mendefinisikan interface, tidak ada detail implementasi.

---

## 3. **Encapsulation: Task**
```python
class Task:
    def __init__(self, title, deadline=None):
        self.__title = title          # private attribute
        self.__completed = False      # private attribute
        self.__deadline = deadline
```
- Atribut `__title`, `__completed`, `__deadline` dibuat **private** (pakai `__`).  
- Tidak bisa diakses langsung dari luar class.

```python
    def mark_completed(self):
        self.__completed = True

    def is_completed(self):
        return self.__completed

    def get_title(self):
        return self.__title

    def get_deadline(self):
        return self.__deadline
```
- Method getter/setter untuk mengakses atribut private.  
- Contoh **encapsulation**: data disembunyikan, hanya bisa diakses lewat method.

```python
    def __str__(self):
        status = "✔️" if self.__completed else "❌"
        deadline_info = f" (Deadline: {self.__deadline})" if self.__deadline else ""
        return f"{self.__title}{deadline_info} [{status}]"
```
- `__str__()` → agar saat `print(task)` tampil teks rapi.

---

## 4. **Inheritance + Polymorphism**
```python
class PriorityTask(Task):
    def __init__(self, title, deadline=None, priority="Normal"):
        super().__init__(title, deadline)
        self.priority = priority

    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} <Priority: {self.priority}>"
```
- `PriorityTask` **mewarisi** `Task` (inheritance).  
- Override `__str__()` → contoh **polymorphism**.

```python
class RecurringTask(Task):
    def __init__(self, title, deadline=None, interval="Daily"):
        super().__init__(title, deadline)
        self.interval = interval

    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} <Repeats: {self.interval}>"
```
- `RecurringTask` juga turunan `Task`.  
- Override `__str__()` → menampilkan info interval.  
- Lagi-lagi contoh **polymorphism**.

---

## 5. **User**
```python
class User:
    def __init__(self, name):
        self.name = name
        self.tasks = []
```
- Menyimpan nama user dan daftar tugas.

```python
    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def get_tasks(self):
        return self.tasks
```
- Method untuk menambah, menghapus, dan mengambil daftar tugas.

---

## 6. **Concrete Storage (Inheritance dari BaseStorage)**
```python
class JsonStorage(BaseStorage):
    def __init__(self, filename="tasks.json"):
        self.filename = filename
```
- `JsonStorage` **mewarisi** `BaseStorage`.  
- Wajib implementasi `save_to_file()` dan `load_from_file()`.

```python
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
```
- Menyimpan data user ke file JSON.  
- `type` → menyimpan jenis task (`Task`, `PriorityTask`, `RecurringTask`).  
- `extra` → menyimpan atribut tambahan (`priority` atau `interval`).

```python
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
```
- Membaca file JSON.  
- Membuat objek sesuai jenis task (`Task`, `PriorityTask`, `RecurringTask`).  
- Jika file tidak ada, minta nama user baru.

---

## 7. **TaskManager**
```python
class TaskManager:
    def __init__(self, user, storage):
        self.user = user
        self.storage = storage
```
- Menghubungkan `User` dengan `Storage`.

```python
    def show_tasks(self):
        if not self.user.tasks:
            print("Belum ada tugas.")
        else:
            for i, task in enumerate(self.user.tasks):
                print(f"{i}. {task}")
```
- Menampilkan daftar tugas.

```python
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
```
- Loop menu utama aplikasi.

- Menu 1–3 → tambah tugas biasa, priority, atau recurring.  
- Menu 4 → hapus tugas.  
- Menu 5 → tandai selesai.  
- Menu 6 → lihat daftar.  
- Menu 7 → simpan ke file JSON dan keluar.

---

## 8. **Main Program**
```python
def main():
    storage = JsonStorage()
    user = storage.load_from_file()
    manager = TaskManager(user, storage)
    manager.run()

if __name__ == "__main__":
    main()
```
- Membuat objek `JsonStorage`.  
- Memuat data user dari file JSON (atau minta nama baru).  
- Membuat `TaskManager` dan menjalankan aplikasi.  
- `if __name__ == "__main__":` memastikan program hanya jalan jika file ini dijalankan langsung.

---

## 📌 Kesimpulan
- **Encapsulation** → atribut private di `Task`.  
- **Inheritance** → `PriorityTask` dan `RecurringTask` mewarisi `Task`; `JsonStorage` mewarisi `BaseStorage`.  
- **Polymorphism** → override `__str__()` di subclass.  
- **Abstraction** → `BaseStorage` sebagai abstract class.  

Dengan ini, program sudah **lengkap memuat keempat pilar OOP**.

---

👉 Mau saya tunjukkan **contoh simulasi interaksi di terminal** (misalnya menambah `PriorityTask` dan `RecurringTask`) supaya kamu bisa lihat hasil output nyata saat program dijalankan?