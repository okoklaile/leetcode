import collections


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        mq = collections.deque()
        res=[]
        for right in range(n):
            while mq and nums[mq[-1]] <= nums[right]:
                mq.pop()
            mq.append(right)
            left = right-k+1
            if left < 0:
                continue
            if mq[0] <= left-1:
                mq.popleft()
            res.append(nums[mq[0]])
        return res
#deque是双向list，本质是list但有pop操作，append操作。这道题一定要在里面存index，因为有了index可以查到元素，
#并且方便判断头部是否被窗口抛弃。
#另外，刚进来的元素要淘汰比他小的。这种元素才有可能成为最大的。

