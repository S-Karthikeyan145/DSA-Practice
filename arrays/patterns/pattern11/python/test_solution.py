import io
import unittest
from contextlib import redirect_stdout
from solution import Solution

class TestPattern11(unittest.TestCase):
    def setUp(self):
        self.sol = Solution()

    def get_output(self, n):
        f = io.StringIO()
        with redirect_stdout(f):
            self.sol.pattern11(n)
        return f.getvalue()

    def test_n_1(self):
        self.assertEqual(self.get_output(1), "1 \n")

    def test_n_2(self):
        self.assertEqual(self.get_output(2), "1 \n0 1 \n")

    def test_n_4(self):
        self.assertEqual(self.get_output(4), "1 \n0 1 \n1 0 1 \n0 1 0 1 \n")

    def test_n_5(self):
        self.assertEqual(
            self.get_output(5),
            "1 \n0 1 \n1 0 1 \n0 1 0 1 \n1 0 1 0 1 \n"
        )

if __name__ == "__main__":
    unittest.main()
