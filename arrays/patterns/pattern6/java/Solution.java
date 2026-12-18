public class Solution {
    public void pattern6(int n) {
        for (int row = 1; row <= n; row++) {
            for (int column = 1; column <= n - row + 1; column++) {
                System.out.print(column);
            }
            System.out.println();
        }
    }
}
