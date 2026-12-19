class Solution:
    def pattern11(self, n):
        for row in range(1, n + 1):
            if row % 2 == 1:
                start = 1
            else:
                start = 0
            for column in range(1, row + 1):
                print(start, end=" ")
                start = 1 - start
            print()
