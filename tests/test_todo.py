import unittest
from unittest.mock import patch
from src import todo


class TestTodo(unittest.TestCase):
    def setUp(self):
        self.tasks = []

    def fake_load(self):
        return list(self.tasks)

    def fake_save(self, new_tasks):
        self.tasks = list(new_tasks)

    def test_add_and_complete_and_delete(self):
        with patch("src.todo.load_tasks", side_effect=self.fake_load), \
             patch("src.todo.save_tasks", side_effect=self.fake_save):
            task = todo.add_task("Tester")
            self.assertEqual(task["id"], 1)
            self.assertFalse(task["done"])

            completed = todo.complete_task(1)
            self.assertTrue(completed["done"])

            deleted = todo.delete_task(1)
            self.assertTrue(deleted)
            self.assertEqual(todo.list_tasks(), [])


if __name__ == "__main__":
    unittest.main()
