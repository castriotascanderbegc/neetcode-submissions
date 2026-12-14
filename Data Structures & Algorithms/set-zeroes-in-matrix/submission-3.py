class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zeros = set()
        for r in range(len(matrix)):
            for c in range(len(matrix[r])):
                if matrix[r][c] == 0:
                    zeros.add((r,c))
        
        print(zeros)
        for r,c in zeros:
            print(r,c)
            matrix[r] = [0] * len(matrix[r])
            for row in matrix:
                print(row)
                print(row[c])
                row[c] = 0

        print(matrix)
        

                    
        
        