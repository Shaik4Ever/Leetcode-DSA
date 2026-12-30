from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l=[]
        
        c=Counter(arr)
        for key,v in c.items():
            if v==1:
                l.append(key)
        k=k-1
        if k<len(l):
            return l[k]
        return ""