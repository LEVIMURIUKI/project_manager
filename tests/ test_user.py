import unittest

from models.user import User


class TestUser(unittest.TestCase):

    def setUp(self):
        User.users = []
        User.id_counter = 1

    def test_create_user(self):
        user = User("Levi")

        self.assertEqual(user.name, "Levi")
        self.assertEqual(user.id, 1)

    def test_get_all_users(self):
        User("Levi")
        User("Brian")

        self.assertEqual(len(User.get_all_users()), 2)

    def test_add_project(self):
        user = User("Levi")

        class FakeProject:
            pass

        project = FakeProject()

        user.add_project(project)

        self.assertIn(project, user.projects)


if __name__ == "__main__":
    unittest.main()