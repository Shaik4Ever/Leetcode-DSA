class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        h={0:-1}
        prefix=0
        ans=0
        for index,num in enumerate(nums):
            if num==0:
                prefix-=1
            else:
                prefix+=1
            if prefix not in h:
                h[prefix]=index
            else:
                ans=max(ans,index-h[prefix])
        return ans
                




        