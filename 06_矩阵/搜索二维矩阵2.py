class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """ for row in matrix:
            for element in row:
                if element == target:
                    return True
        return False 暴力查找"""
        m= len(matrix)
        n= len(matrix[0])
        i=0
        j=n-1
        res=False
        while i<=m-1 and j>=0:
            if matrix[i][j]>target:
                j-=1
            elif matrix[i][j]<target:
                i+=1
            else:
                return True
#暴力查找
#从右上角开始查找，利用矩阵特性，比目标大则这一列都不用考虑了，横坐标左移，比目标小，则这一行也不用考虑了，纵坐标下移。
        

