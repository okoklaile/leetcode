from typing import List
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        slow = 0
        for fast in range(1,len(nums)):
            """ if nums[slow]==0 and nums[fast]!=0:
                nums[slow],nums[fast]=nums[fast],nums[slow]
                slow+=1
            if nums[slow]!=0 :
                slow+=1 """
            if nums[fast] !=0:
                nums[slow],nums[fast]=nums[fast],nums[slow]
                slow+=1
        print (nums)
#双指针，这里是快慢指针，慢指针以固定步调累加，快指针在慢指针的步调基础上，  应该是这样，快指针一步一步动，只有满足if时，慢指针才动。
#会因为设立的条件加快右移。因此，fast总是大于等于slow。

nums = [0,1,0,3,12]
Solution().moveZeroes(nums)




""" 示例 1:

输入: nums = [0,1,0,3,12]
输出: [1,3,12,0,0]
示例 2:

输入: nums = [0]
输出: [0] """
 