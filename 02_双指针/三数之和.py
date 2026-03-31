class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        """ sort_nums=sorted(nums)
        res=[]
        for i in range(len(sort_nums)):
            target = -sort_nums[i]
            if sort_nums[i] > 0:
                continue
            if sort_nums[i-1]==sort_nums[i] and i>0 :
                continue
            mp =dict()
            for index,num in enumerate(sort_nums[i+1:]):
                if target-num in mp:
                    res.append([sort_nums[i],num,target-num])
                    
                mp[num]=index
            print(mp)
        
        return res """


        sort_nums=sorted(nums)
        print(sort_nums)
        res=[]
        for i in range(len(sort_nums)-2):
            if sort_nums[i]> 0:
                continue
            if i>0 and sort_nums[i]==sort_nums[i-1]:
                continue
            left = i+1
            right = len(sort_nums)-1
            target = -sort_nums[i]
            while left < right :
                if sort_nums[left] + sort_nums[right] < target:
                    left+=1
                elif sort_nums[left] + sort_nums[right] > target:
                    right-=1
                else :
                    res.append([sort_nums[i],sort_nums[left],sort_nums[right]])
                    while left < right and sort_nums[left+1]==sort_nums[left]:
                        left+=1
                    while left < right and sort_nums[right-1]==sort_nums[right]:
                        right-=1

                    left+=1
                    right-=1
        return res
#先排序，之后从头开始，固定这个值x，在后面的list里找和为-x的两数之和，因为返回的是元素，所以不需要哈希，用左右指针。
#由于排好序了，所以判断每次左右之和与-x比较即可。不会漏的。跳过重复，外层跳过，内层跳过，内层跳过时要加上条件。

nums = [-2,0,1,1,1,2,-1,-4]
print(Solution().threeSum(nums))
