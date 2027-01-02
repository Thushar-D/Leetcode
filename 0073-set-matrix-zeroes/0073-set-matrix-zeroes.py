
class Solution:
    def setZeroes(self, matrix):        
        r = len(matrix)
        c = len(matrix[0])
        col0 = 1

        # Mark rows and columns
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0

                    if j == 0:
                        col0 = 0
                    else:
                        matrix[0][j] = 0

        # Update inner matrix
        for i in range(1, r):
            for j in range(1, c):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0

        # Update first row
        if matrix[0][0] == 0:
            for j in range(c):
                matrix[0][j] = 0

        # Update first column
        if col0 == 0:
            for i in range(r):
                matrix[i][0] = 0