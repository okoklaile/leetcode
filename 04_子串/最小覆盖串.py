import collections
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n= len(s)
        left = 0
        cnt_t=collections.Counter(t)
        cnt_s=collections.Counter()
        res=""
        for right in range(n):
            cnt_s[s[right]]+=1
            """ while s[left] not in cnt_t :
                left+=1
                cnt_s[s[left-1]]-=1

            while  cnt_t<=cnt_s:
                if len(res)>=len(s[left:right+1]):
                    res=s[left:right+1]

                left+=1
                cnt_s[s[left-1]]-=1 """
            while cnt_t<=cnt_s:
                if not res or len(res)>=len(s[left:right+1]):
                    res=s[left:right+1]
                
                left+=1
                cnt_s[s[left-1]]-=1
        print(res)
        return res
            
s="ADOBECODEBANC"
t="ABC"
Solution().minWindow(s,t)