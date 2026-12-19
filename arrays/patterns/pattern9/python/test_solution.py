import io
import unittest
from contextlib import redirect_stdout
from solution import Solution

class TestPattern9(unittest.TestCase):
    def setUp(self):
        self.sol = Solution()

    def get_output(self, n):
        f = io.StringIO()
        with redirect_stdout(f):
            self.sol.pattern9(n)
        return f.getvalue()

    def test_n_1(self):
        self.assertEqual(self.get_output(1), "*\n*\n")

    def test_n_2(self):
        self.assertEqual(self.get_output(2), " *\n***\n***\n *\n")

    def test_n_4(self):
        self.assertEqual(self.get_output(4), "   *\n  ***\n *****\n*******\n*******\n *****\n  ***\n   *\n")

    def test_n_5(self):
        self.assertEqual(
            self.get_output(5),
            "    *\n   ***\n  *****\n *******\n*********\n*********\n *******\n  *****\n   ***\n    *\n"
        )

if __name__ == "__main__":
    unittest.main()
