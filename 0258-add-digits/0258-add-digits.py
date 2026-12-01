class Solution:
    def addDigits(self, num: int) -> int:
        ans=str(num)
        out=""
        while len(ans)!=1:
            s=0
            for i in ans:
                s+=int(i)
            ans=str(s)
        return int(ans)