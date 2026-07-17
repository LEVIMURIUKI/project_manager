class Project:

    projects = []
    id_counter = 1

    def __init__(self, title, owner):

        self.id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.owner = owner

        self.tasks = []

        owner.add_project(self)

        Project.projects.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if len(value) < 3:
            raise ValueError("Project title too short.")
        self._title = value

    @classmethod
    def get_all_projects(cls):
        return cls.projects

    def add_task(self, task):
        self.tasks.append(task)

    def __str__(self):
        return f"{self.id}. {self.title}"