from json.encoder import INFINITY
from typing import  List
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n= len(nums)

        pre_sum=0
        min_pre_sum=0
        res=-INFINITY
        for i in range(n):
            pre_sum=pre_sum+nums[i]
            res = max(res,pre_sum-min_pre_sum)
            min_pre_sum=min(min_pre_sum,pre_sum)

        return res

#注意：前缀和有一个隐藏位置，就是第一个位置的前面一个位置的前缀和，为0.
#这个位置能让所有前缀和，所有前缀和-这个位置的0就等于前缀和。在用计数字典时，还要为其初始化
#即mp[0]=1.[1,-1,3]这个一统计就能发现mp[0]=2

nums=[5]  
Solution().maxSubArray(nums)