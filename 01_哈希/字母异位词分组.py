from typing import List
import collections
""" class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        list=[]
        res = []
        for i in strs :
            if "".join(sorted(i)) not in list :
                list.append("".join(sorted(i)))
        print(list)
        for j in list :
            res_1 = []
            for k in strs:
                if "".join(sorted(k))==j:
                    res_1.append(k)
            res.append(res_1)
        return res """
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = collections.defaultdict(list)
        for i in strs :
            key = "".join(sorted(i))
            hashmap[key].append(i)
        return list(hashmap.values())
        

#利用hashmap键值对，把排完序的作为key，直接对应多个值，放到list中。

if __name__ == "__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    res = Solution().groupAnagrams(strs)
    print(res)
            