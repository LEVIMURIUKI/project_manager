import unittest

from models.user import User
from models.project import Project
from models.task import Task


class TestTask(unittest.TestCase):

    def setUp(self):
        User.users = []
        User.id_counter = 1

        Project.projects = []
        Project.id_counter = 1

        Task.tasks = []
        Task.id_counter = 1

    def test_create_task(self):
        user = User("Levi")

        project = Project("Website", user)

        task = Task("Homepage", project)

        self.assertEqual(task.title, "Homepage")
        self.assertFalse(task.completed)

    def test_mark_complete(self):
        user = User("Levi")

        project = Project("Website", user)

        task = Task("Homepage", project)

        task.mark_complete()

        self.assertTrue(task.completed)


if __name__ == "__main__":
    unittest.main()