import unittest

from models.user import User
from models.project import Project


class TestProject(unittest.TestCase):

    def setUp(self):
        User.users = []
        User.id_counter = 1

        Project.projects = []
        Project.id_counter = 1

    def test_create_project(self):
        user = User("Levi")

        project = Project("Website", user)

        self.assertEqual(project.title, "Website")
        self.assertEqual(project.owner, user)

    def test_project_added_to_user(self):
        user = User("Levi")

        project = Project("Website", user)

        self.assertIn(project, user.projects)


if __name__ == "__main__":
    unittest.main()