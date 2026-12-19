public class Solution {
    public void pattern8(int n) {
        for (int row = 1; row <= n; row++) {
            for (int space = 1; space <= row - 1; space++) {
                System.out.print(" ");
            }
            for (int star = 1; star <= 2 * (n - row) + 1; star++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
