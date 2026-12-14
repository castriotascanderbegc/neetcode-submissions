class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # we first want to transpose the matrix
        ROWS, COLS = len(matrix), len(matrix[0])
        for r in range(ROWS):
            for c in range(r + 1, COLS):
                # swap diagonally - matrix[i][j] with matrix[j][i]
                print("matrix[r][c]: ", matrix[r][c])
                print("matrix[c][r]: ", matrix[c][r])
                temp = matrix[r][c]
                matrix[r][c] = matrix[c][r]
                matrix[c][r] = temp
        
        print("matrix: ", matrix)
        
        # we then want to swap the rows
        for r in range(ROWS):
            matrix[r].reverse()

        # no need to return anything as we rotated clockwise in-place 