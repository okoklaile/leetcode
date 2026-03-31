class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m=len(matrix)
        n=len(matrix[0])
#每次循环都固定四个边界，一次循环结束就变一下边界。
#range(left,right+1)都写成这种形式，左右都取到，因为每次赋完值边界会移动，所以一圈下来是对的。
        top,bottom = 0,m-1
        left,right = 0,n-1
        res=[]
        while True:
            for i in range(left,right+1):
                res.append(matrix[top][i])
            top+=1
            if top>bottom:
                break
            for i in range(top,bottom+1):
                res.append(matrix[i][right])
            right-=1
            if left>right:
                break
            for i in range(right,left-1,-1):
                res.append(matrix[bottom][i])
            bottom-=1
            if top>bottom:
                break
            for i in range(bottom,top-1,-1):
                res.append(matrix[i][left])
            left+=1
            if left>right:
                break
        return res


