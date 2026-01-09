import unittest

from my_package import hello


class HelloTests(unittest.TestCase):
    def test_hello_default(self):
        self.assertEqual(hello(), "hello, world")

    def test_hello_name(self):
        self.assertEqual(hello("Alice"), "hello, Alice")


if __name__ == "__main__":
    unittest.main()
