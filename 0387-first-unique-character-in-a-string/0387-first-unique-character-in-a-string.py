from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        c=Counter(s)
        character=""
        for k,v in c.items():
            if v==1:
                character=k
                break
        if character =="":
            return -1
        for i in range(len(s)):
            if s[i]==character:
                return i
        
        