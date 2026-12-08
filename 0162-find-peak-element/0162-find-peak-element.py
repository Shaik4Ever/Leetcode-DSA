class Solution:
    def findPeakElement(self, nums: list[int]) -> int:

        #My BruteForce(worked)!
        # if len(nums)==1:
        #     return 0
        # if len(nums)==2:
        #     if nums[0]>nums[1]:
        #         return 0
        #     return 1
        # flag=True
        # for i in range(1,len(nums)-1):
        #     if nums[i-1]<nums[i]>nums[i+1]:
        #         return i
        #     elif nums[i-1]>nums[i]:
        #         return i-1
        # return len(nums)-1

        left=0
        right=len(nums)-1
        while left<=right:
            if left==right:
                return left
            mid=(left+right)//2
            if nums[mid]>=nums[mid+1]:
                right=mid
            else:
                left=mid+1

            
        