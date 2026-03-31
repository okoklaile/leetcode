class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n =len(nums)
        for i in range(n):
#宗旨是，把nums当哈希表，在第0个位置储存1，在第1个位置储存2.在第i-1位置存储i
            while 1<=nums[i]<n+1 and nums[nums[i]-1]!=nums[i]:
                index = nums[i]-1
                nums[i],nums[index]=nums[index],nums[i]
        for i in range(n):
            if nums[i]!=i+1:
                return i+1
        return n+1

#index = nums[i]-1这样写才保险，因为交换值的过程中，有个下标是变量，会变得，先把值算好再交换。
#长度为n的数组，题目所求的答案一定在[1，n+1]，n+1是数组一直能列下去，那么少的是n+1。
#用while循环，确保每次交换后，自己这个位置的数字都能最终找到对的位置。或者这个数字失去价值。
