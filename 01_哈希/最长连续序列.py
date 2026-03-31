from typing import List
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
#从第一个位置的元素开始，为每一个元素分析有无大1，小1的数  
        set_a = {i for i in nums}
        res = 0
        for i in set_a:
            if i-1 in set_a:
                continue
            longest = 1
            while i+longest in set_a :
                longest+=1
                
            res =max(res,longest)
        return res

#关键是先找每个块的最小端，之后就是数块的长度了。    利用set集合的特性，一个元素，很容易在set中找比他大或小的元素。
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_streak = 0
        num_set = set(nums)

        for num in num_set:
            if num - 1 not in num_set:
                current_num = num
                current_streak = 1

                while current_num + 1 in num_set:
                    current_num += 1
                    current_streak += 1

                longest_streak = max(longest_streak, current_streak)

        return longest_streak







    