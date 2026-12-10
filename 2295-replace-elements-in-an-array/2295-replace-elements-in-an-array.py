class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # for n in operations:
        #     element=n[0]
        #     replace=n[1]
            
        #     l=0
        #     r=len(nums)-1
        #     while l<=r:
        #         if nums[l]==element:
        #             nums[l]=replace
        #         if nums[r]==element:
        #             nums[r]=replace
        #         l+=1
        #         r-=1

        # return nums
        

        hashmap={}
        for i in range(len(nums)):
            hashmap[nums[i]]=i
        for element,replace in operations:#[1,3]
            if element in hashmap:
                index=hashmap[element]
                nums[index]=replace
            
                del hashmap[element]
                hashmap[replace]=index
        return nums
        



            
        