class Solution:
    def maxArea(self, height: List[int]) -> int:
        """ slow =0
        S_1 = 0
        S = 0
        res =0
        for slow in range(len(height)):
            for fast in range(slow+1,len(height)):
                width = fast-slow
                length = min(height[slow],height[fast])
                S_1 = width * length
                S=max(S,S_1)
            res = max(res,S)
        return res 速度慢"""
        left = 0
        right = len(height)-1
        res_1=0
        while left < right :
            if height[left] <= height[right]:
                res = height[left]*(right -left)
                left+=1
            else :
                res = height[right]*(right -left)
                right-=1
            
            res_1=max(res,res_1)
#左右双指针可以快速遍历完所有“有价值”的面积。每次的指针变化目的在于找到可能更大的面积。
#前一个跟后一个比较。
        return res_1

            
