class Task:

    tasks = []
    id_counter = 1

    def __init__(self, title, project):

        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.project = project

        self.completed = False

        self.contributors = []

        project.add_task(self)

        Task.tasks.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if len(value) < 3:
            raise ValueError("Task title too short.")
        self._title = value

    def mark_complete(self):
        self.completed = True

    def add_contributor(self, user):
        if user not in self.contributors:
            self.contributors.append(user)

    @classmethod
    def get_all_tasks(cls):
        return cls.tasks

    def __str__(self):
        status = "✓" if self.completed else "✗"
        return f"{self.id}. {self.title} [{status}]"