class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        d={}
        ans=[]
        for i in range(len(s)-10+1):
 
            d[s[i:i+10]]=d.get(s[i:i+10],0)+1
        # return d
        for k,v in d.items():
            if v>=2:
                ans.append(k)
        return ans



        