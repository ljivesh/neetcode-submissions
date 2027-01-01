class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.sum_matrix = [[0 for i in range(len(matrix[0]))] for i in range(len(matrix))]
        self.__populate_sum_matrix(matrix)

    def __populate_sum_matrix(self, matrix: List[List[int]]):
        
        for i in range(len(matrix)):
            sum=0
            for j in range(len(matrix[i])):
                sum+=matrix[i][j]
                self.sum_matrix[i][j] = sum
                if i > 0:
                    self.sum_matrix[i][j] += self.sum_matrix[i-1][j]

        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        if row1 < 0 or row2 < 0 or col1<0 or col2 <0:
            return None

        if row1 == 0 and col1==0:

            return self.sum_matrix[row2][col2]

        
        if row1==0:
            return self.sum_matrix[row2][col2] - self.sum_matrix[row2][col1-1]

        
        if col1==0:
            return self.sum_matrix[row2][col2]- self.sum_matrix[row1-1][col2]



        return self.sum_matrix[row2][col2] - self.sum_matrix[row1-1][col2] - self.sum_matrix[row2][col1-1] + self.sum_matrix[row1-1][col1-1]


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)