from user import User
from task_manager import TaskManager
from storage import Storage

def main():
    storage = Storage()
    user = storage.load_from_file()
    manager = TaskManager(user, storage)
    manager.run()

if __name__ == "__main__":
    main()
