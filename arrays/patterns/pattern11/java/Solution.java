public class Solution {
    public void pattern11(int n) {
        for (int row = 1; row <= n; row++) {
            int start;
            if (row % 2 == 1) {
                start = 1;
            } else {
                start = 0;
            }
            for (int column = 1; column <= row; column++) {
                System.out.print(start + " ");
                start = 1 - start;
            }
            System.out.println();
        }
    }
}
