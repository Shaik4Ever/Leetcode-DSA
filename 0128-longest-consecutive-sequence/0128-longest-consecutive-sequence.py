from collections import Counter
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        #BruteForce O(n*3)
        # s=set(nums)
        # ans=0
        # count=1
        # for i in s:
        #     x=i
        #     count=1
        #     while x+1 in s:
        #         count+=1
        #         x+=1
        #     ans=max(ans,count)
        # return ans

        #O(nlogn)
        # if not nums :
        #     return 0
        # nums.sort()
        # consecutive=1
        # lastSmallest=nums[0]
        # longest=1
        # for i in range(1,len(nums)):
        #     if nums[i]==lastSmallest:
        #         continue
        #     else:
        #         if lastSmallest+1==nums[i]:
        #             consecutive+=1
        #         else:
        #             consecutive=1
        #         longest=max(longest,consecutive)
        #         lastSmallest=nums[i]
        # return longest



        #Optimal O(n)
        ans=0
        s=set(nums)
        for i in s:
            if i-1 not in s:
                x=i
                count=1
                while x+1 in s:
                    count+=1
                    x+=1
                ans=max(ans,count)
        return ans

            

        