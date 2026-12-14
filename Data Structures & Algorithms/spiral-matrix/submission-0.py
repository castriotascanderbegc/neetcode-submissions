class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or len(matrix) == 0: return
        ROWS, COLS = len(matrix), len(matrix[0])
        count = 0
        total = sum(len(row) for row in matrix)
        startingRow, endingRow = 0, ROWS
        startingCol, endingCol = 0, COLS
        res = []
        while count < total:
            # print first row -- move to right
            for i in range(startingCol, endingCol):
                res.append(matrix[startingRow][i])
                count += 1

            startingRow += 1

            # print last col -- move down
            for i in range(startingRow, endingRow):
                res.append(matrix[i][endingCol - 1])
                count += 1
            
            endingCol -= 1

            if not (count < total):
                break

            # print last row -- move left
            for i in range(endingCol - 1, startingCol - 1, -1):
                res.append(matrix[endingRow - 1][i])
                count += 1

            endingRow -= 1

            # print first col -- move up
            for i in range(endingRow - 1, startingRow - 1, -1):
                res.append(matrix[i][startingCol])
                count += 1
            
            startingCol += 1

        return res
