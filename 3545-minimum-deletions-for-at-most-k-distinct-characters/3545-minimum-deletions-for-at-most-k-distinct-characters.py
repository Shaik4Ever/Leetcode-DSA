from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        c=Counter(s)    
        if len(c)==k:
            return 0
        else:
            ans=0
            l=sorted(c.values())
            count=0
            for i in range(len(l)-k):
                ans+=l[i]
            return ans
                
                