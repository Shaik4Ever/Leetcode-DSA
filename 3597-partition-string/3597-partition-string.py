class Solution:
    def partitionString(self, s: str) -> List[str]:
        seen=set()
        ans=[]
        string=""
        for i in range(len(s)):
            new=s[i]
            if len(string)>=1:
                string+=new
                if string not in seen:
                    seen.add(string)
                    ans.append(string)
                    string=""
            else:
                if new not in seen:
                    seen.add(new)
                    ans.append(new)
                else:
                    string+=new
        return ans

        