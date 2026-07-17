from models.person import Person


class User(Person):
    """Represents a user in the project management system."""

    users = []
    id_counter = 1

    def __init__(self, name):
        super().__init__(name)

        self.id = User.id_counter
        User.id_counter += 1

        self.projects = []

        User.users.append(self)

    @classmethod
    def get_all_users(cls):
        """Return a list of all users."""
        return cls.users

    def add_project(self, project):
        """Assign a project to this user."""
        self.projects.append(project)

    def to_dict(self):
        """Convert the user object to a dictionary for JSON storage."""
        return {
            "id": self.id,
            "name": self.name
        }

    def __str__(self):
        """Return a user-friendly string representation."""
        return f"{self.id}. {self.name}"