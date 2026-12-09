class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # left=0
        # right=len(nums)-1
        # ans=[-1,-1]
        # while left<=right:
        #     mid=(left+right)//2
        #     if nums[mid]==target:
        #         if mid==len(nums)-1 or nums[mid+1]!=target:
        #             ans[1]=mid
        #             right=mid-1
        #         else:
        #             left=mid+1
        #             # right=len(nums)-1
        #         if mid==0 or nums[mid-1]!=target:
        #             ans[0]=mid
        #             left=mid+1
        #         else:
        #             right=mid-1
                
        #     elif nums[mid]<target:
        #         left=mid+1
        #     else:# nums[mid]>target:
        #         right=mid-1
        # return ans


        left=0
        right=len(nums)-1
        mini=float('inf')
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                mini=min(mini,mid)
                right=mid-1
            elif nums[mid]<target:
                left=mid+1
            else:
                right=mid-1
        # return mini


        left=0
        right=len(nums)-1
        maxi=float('-inf')
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                maxi=max(maxi,mid)
                left=mid+1
            elif nums[mid]<target:
                left=mid+1
            else:
                right=mid-1
        # return maxi

        if maxi==float('-inf') and mini==float('inf'):
            return [-1,-1]
        else:
            return [mini,maxi]
