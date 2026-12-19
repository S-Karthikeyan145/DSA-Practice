public class Solution {
    public void pattern10(int n) {
        for (int row = 1; row <= 2 * n - 1; row++) {
            int stars;
            if (row <= n) {
                stars = row;
            } else {
                stars = 2 * n - row;
            }
            for (int column = 1; column <= stars; column++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
