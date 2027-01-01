from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        c1=Counter(ransomNote)
        c2=Counter(magazine)
        for k,v in c1.items():
            if k not in c2:
                return False
            else:
                if c2[k]<c1[k]:
                    return False
        return True
            