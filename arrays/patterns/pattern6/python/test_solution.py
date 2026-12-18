import io
import unittest
from contextlib import redirect_stdout
from solution import Solution

class TestPattern6(unittest.TestCase):
    def setUp(self):
        self.sol = Solution()

    def get_output(self, n):
        f = io.StringIO()
        with redirect_stdout(f):
            self.sol.pattern6(n)
        return f.getvalue()

    def test_n_1(self):
        self.assertEqual(self.get_output(1), "1\n")

    def test_n_2(self):
        self.assertEqual(self.get_output(2), "12\n1\n")

    def test_n_4(self):
        self.assertEqual(self.get_output(4), "1234\n123\n12\n1\n")

    def test_n_5(self):
        self.assertEqual(self.get_output(5), "12345\n1234\n123\n12\n1\n")

if __name__ == "__main__":
    unittest.main()
