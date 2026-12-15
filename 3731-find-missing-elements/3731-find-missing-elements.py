class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        mini=min(nums)
        maxi=max(nums)
        ans=[]
        # s=set(nums)
        # for i in range(mini,maxi):
        #     if i not in s:
        #         ans.append(i)
        # return ans

        hashtable={}
        for i in nums:
            hashtable[i]=True
        for i in range(mini,maxi):
            if i not in hashtable:
                ans.append(i)
        return ans
        