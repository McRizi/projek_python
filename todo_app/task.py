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
