from collections import Counter
class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        
        c=Counter(nums)
        degree=max(c.values())
        ans=float('inf')
        for m in c:
            if c[m]==degree:
                start=float('inf')
                end=float('-inf')
                for i in range(len(nums)):
                    if nums[i]==m:
                        start=min(start,i)
                        end=max(end,i)
                ans=min(ans,end-start+1)
        return ans

        