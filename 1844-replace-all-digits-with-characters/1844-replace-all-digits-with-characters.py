class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c,x):
            x=int(x)
            o=ord(c)
            return chr(o+x)
        s=list(s)
        # return s
        for i in range(len(s)):
            if i%2==1:
                s[i]=shift(s[i-1],s[i])
        return "".join(map(str,s))

        