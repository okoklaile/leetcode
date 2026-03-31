from typing import List
import collections
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """ for i in range(len(nums)):
            res = target - nums[i]
            if res in nums[i+1:]:
                return[i,nums[i+1:].index(res)+i+1] """
#要遍历下标而非元素，因为元素有重复,返回时用新list取下标
       

#哈希表做不简单
        mp =dict()
        for i,num in enumerate(nums):
            if target -num in mp:
                return [i,mp[target-num]]
            mp[num]=i
#哈希表的key是list的元素，value是list的索引，
#因为要找的是元素所以放到key上面，返回的是索引所以放到value上（相同元素的索引：后面的覆盖前面的）
        
                




if __name__ == "__main__":
    nums = [2, 2,7, 11, 15]
    target = 9
    res = Solution().twoSum(nums, target)
    print(res)
