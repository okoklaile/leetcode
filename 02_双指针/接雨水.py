
from typing import List

#单元木桶盛水量等于左右两边的最大高度中较小者-木桶的底部厚度
class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        n=len(height)
        pre_max =[height[0]]*n
        print(pre_max)
        sub_max = [height[-1]]*n
        print(sub_max)
        for i in range(1,n):
            pre_max[i]=max(height[i],pre_max[i-1])
        for j in range(n-2,-1,-1):
            sub_max[j]=max(height[j],sub_max[j+1])
        print(pre_max)
        print(sub_max)
        for k in range(n):
            S=min(pre_max[k],sub_max[k])-height[k]
            res =res+S
        print(res)
        return res
height=[0,2,1,4,2,6,0,1]

Solution().trap(height)
