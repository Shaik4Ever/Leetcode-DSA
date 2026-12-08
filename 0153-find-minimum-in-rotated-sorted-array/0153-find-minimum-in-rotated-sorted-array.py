class Solution:
    def findMin(self, nums: list[int]) -> int:
        # left=0
        # right=len(nums)-1
        # m=float('inf')
        # while left<=right:
        #     mid=(left+right)//2
        #     if nums[left]<nums[mid]:
        #         m=min(m,nums[left],nums[mid+1],nums[right])
        #     else:
        #         m=min(m,nums[left],nums[right])
        #     left+=1
        #     right-=1
        # return m

        left=0
        right=len(nums)-1
        while left<=right:
            mid=(left+right)//2
            if nums[mid]>=nums[right]:
                left=mid+1
            else:
                right=mid
        return nums[left-1]

        