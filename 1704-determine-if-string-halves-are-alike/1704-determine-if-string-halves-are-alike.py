from collections import Counter
class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        flag=True
        n=len(s)
        first=s[0:(n//2)]
        second=s[n//2:]

        c1=0
        c2=0
        s={"a","e","i","o","u","A","E","I","O","U"}
        for i in first:
            if i in s:
                c1+=1
        for i in second:
            if i in s:
                c2+=1
        if c1==c2:
            return True
        return False


                    
                
                    
                    
