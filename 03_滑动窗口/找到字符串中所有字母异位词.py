from typing import Counter, List
import collections
class Solution:
    def get_num(self,nums:str)->dict[str:int]:
        mp = collections.defaultdict(int)
        for i,v in enumerate(nums):
            mp[v]+=1
        return mp
    #Counter函数返回的也是一样的dict，直接用Counter（）函数。

    def findAnagrams(self, s: str, p: str) -> List[int]:
        n =len(s)
        w = len(p)
        res = []
        cnt_p=self.get_num(p)
        mp = collections.defaultdict(int)
        for right in range(n):
            mp[s[right]]+=1
            left=right-w+1
            if left < 0:
                continue
            if mp==cnt_p:
                res.append(left)
            mp[s[left]]-=1
            if mp[s[left]]==0:
                del mp[s[left]]
            
        
        print (res)
        return res
    
#一定是右进左出，这里删掉为0的项是因为比较时，0项会影响判断
s="cbaebabacd"

p="abc"
Solution().findAnagrams(s,p)
