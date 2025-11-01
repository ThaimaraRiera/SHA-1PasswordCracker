import unittest
from password_cracker import crack_sha1

class BasicTests(unittest.TestCase):
    def test_plain_passwords(self):
        self.assertEqual(crack_sha1("b305921a3723cd5d70a375cd21a61e60aabb84ec", False), "sammy123")
        self.assertEqual(crack_sha1("c7ab388a5ebefbf4d550652f1eb4d833e5316e3e", False), "abacab")
        self.assertEqual(crack_sha1("5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8", False), "password")

    def test_salted(self):
        self.assertEqual(crack_sha1("53d8b3dc9d39f0184144674e310185e41a87ffd5", True), "superman")
        self.assertEqual(crack_sha1("da5a4e8cf89539e66097acd2f8af128acae2f8ae", True), "q1w2e3r4t5")
        self.assertEqual(crack_sha1("ea3f62d498e3b98557f9f9cd0d905028b3b019e1", True), "bubbles1")

if __name__ == "__main__":
    unittest.main()
