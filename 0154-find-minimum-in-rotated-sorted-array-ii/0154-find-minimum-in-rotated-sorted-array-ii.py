class Solution:
    def findMin(self, nums: list[int]) -> int:
        left=0
        right=len(nums)-1
        while left<=right:
            if left==right:
                return nums[left]
            mid=(left+right)//2
            if nums[left]==nums[right]:
                right-=1
            elif nums[mid]>nums[right]:
                left=mid+1
            else:
                right=mid
                
        