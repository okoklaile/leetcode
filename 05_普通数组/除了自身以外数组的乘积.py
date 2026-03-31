import collections
from typing import List
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """ pre_product=collections.defaultdict(int)
        sub_product=collections.defaultdict(int) """
        n=len(nums)
        pre_product=[None]*n
        sub_product=[None]*n
        pre_product[0]=1
        sub_product[n-1]=1
        res=[]
        for i in range(1,n):
            pre_product[i]=pre_product[i-1]*nums[i-1]
        print(pre_product)
        for i in range(n-2,-1,-1):
            sub_product[i]=sub_product[i+1]*nums[i+1]
        print(sub_product)
        for i in range(n):
            res.append(pre_product[i]*sub_product[i])
        print(res)
        return res 
        #用list写得先初始化每个位置都要有值


nums = [1,2,3,4]
Solution().productExceptSelf(nums)