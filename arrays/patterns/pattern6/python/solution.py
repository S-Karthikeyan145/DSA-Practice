class Solution:
    def pattern6(self, n):
        for row in range(1, n + 1):
            for column in range(1, n - row + 2):
                print(column, end="")
            print()
