import copy
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        """ n=len(matrix)
        copy_m=copy.deepcopy(matrix)
        for i in range(n):
            for j in range(n):
                    matrix[j][n-i-1]=copy_m[i][j] 直接按照公式[i,j]顺时针90°是[j,n-i]"""
        n=len(matrix)
        for i in range(n//2):
            for j in range(n):
                matrix[i][j],matrix[n-i-1][j]=matrix[n-i-1][j],matrix[i][j]
        for i in range(n):
            for j in range(i):
                matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]

        #先上下翻转再对角线翻转