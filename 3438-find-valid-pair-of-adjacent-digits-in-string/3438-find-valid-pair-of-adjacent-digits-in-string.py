from collections import Counter
class Solution:
    def findValidPair(self, s: str) -> str:
        for i in range(len(s)-1):
            s1=s[i]
            s2=s[i+1]
            if s1==s2:
                continue
            c=Counter(s)
            if c[s1]==int(s1) and c[s2]==int(s2):
                return s1+s2
        return ""
        