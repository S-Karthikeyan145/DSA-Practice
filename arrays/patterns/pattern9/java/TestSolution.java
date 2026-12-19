import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

public class TestSolution {
    private static String getOutput(Solution sol, int n) {
        ByteArrayOutputStream outContent = new ByteArrayOutputStream();
        PrintStream originalOut = System.out;
        System.setOut(new PrintStream(outContent));
        try {
            sol.pattern9(n);
        } finally {
            System.setOut(originalOut);
        }
        return outContent.toString().replace("\r\n", "\n");
    }

    private static void verify(int n, String expected, String actual) {
        if (expected.equals(actual)) {
            System.out.println("PASS: n = " + n);
        } else {
            throw new AssertionError("FAIL: n = " + n + "\nExpected:\n" + expected + "Actual:\n" + actual);
        }
    }

    public static void main(String[] args) {
        Solution sol = new Solution();

        verify(1, "*\n*\n", getOutput(sol, 1));
        verify(2, " *\n***\n***\n *\n", getOutput(sol, 2));
        verify(4, "   *\n  ***\n *****\n*******\n*******\n *****\n  ***\n   *\n", getOutput(sol, 4));
        verify(5, "    *\n   ***\n  *****\n *******\n*********\n*********\n *******\n  *****\n   ***\n    *\n", getOutput(sol, 5));

        System.out.println("All test cases passed!");
    }
}
