class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # left=0
        # right=len(nums)-1
        # while left<=right:
        #     if nums[left]==target:
        #         return left
        #     if nums[right]==target:
        #         return right
        #     left+=1
        #     right-=1
        # return -1



        # new=[]
        # count=0
        # for i in range(len(nums)-1):
        #     if nums[i+1] < nums[i]:
        #         new.extend(nums[i+1:])
        #         new.extend(nums[:i+1])
        #         count = i+1
        #         break

        # if len(new) == 0:
        #     new = nums

        # left = 0
        # right = len(new)-1

        # while left <= right:
        #     mid = (left+right)//2

        #     if new[mid] == target:
        #         return (mid+count) % len(nums) 

        #     elif new[mid] > target:
        #         right = mid-1

        #     else:
        #         left = mid+1
        # return -1



        left=0
        right=len(nums)-1
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                return mid
            if nums[left]<=nums[mid]:
                if nums[left]<=target<nums[mid]:
                    right=mid-1
                else:
                    left=mid+1
            else:
                if nums[mid]<target<=nums[right]:
                    left=mid+1
                else:
                    right=mid-1
            

        return -1

                        
