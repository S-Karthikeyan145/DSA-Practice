class Solution:
    def pattern9(self, n):
        for row in range(1, n + 1):
            for space in range(1, n - row + 1):
                print(" ", end="")
            for star in range(1, 2 * row):
                print("*", end="")
            print()
        for row in range(1, n + 1):
            for space in range(1, row):
                print(" ", end="")
            for star in range(1, 2 * (n - row + 1)):
                print("*", end="")
            print()
