class Solution:
    def pattern10(self, n):
        for row in range(1, 2 * n):
            if row <= n:
                stars = row
            else:
                stars = 2 * n - row
            for column in range(1, stars + 1):
                print("*", end="")
            print()


