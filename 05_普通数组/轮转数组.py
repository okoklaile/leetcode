from typing import List
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        
        """ nums_bak=nums.copy()
        for i in range(len(nums)):
            nums[i]=nums_bak[(i-k)%len(nums)]

        print(nums) 这是最直接的办法，注意需要取模"""
        nums.reverse()
        nums_1=nums[:k]
        nums_2=nums[k:]
        nums_1.reverse()
        nums_2.reverse()
        nums[:k]=nums_1
        nums[k:]=nums_2
        print(nums)
        #先整体翻转，然后0到k-1个翻转，k到末尾翻转

nums =[1,2,3,4,5,6,7]
k=3
Solution().rotate(nums,k)