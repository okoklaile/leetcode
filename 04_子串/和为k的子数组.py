import collections



class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """ n=len(nums)
        left=0
        sum=0
        res=0
        for right in range(n):
            sum=sum+nums[right]
            print(left)
            while sum > k and left <= right :
                sum=sum-nums[left]
                left+=1
            if left<=right and sum==k:
                res+=1
            

        return res 这个只能在同符号时"""
        n =len(nums)
        res =0
        sum =0
        mp = collections.defaultdict(int)
        mp[0]=1
        for i in range(n):
            sum=sum+nums[i]
            target = sum-k
            if target in mp:
                res+=mp[target]
            mp[sum]+=1
        return res
#注意：存在符号相反的数，可以利用dict存下并计数所有前缀和，另外只需要前缀和只差等于k即可证明二者之间的和为k，所以只要
#在dict中存在target即可，计数几就加几。

