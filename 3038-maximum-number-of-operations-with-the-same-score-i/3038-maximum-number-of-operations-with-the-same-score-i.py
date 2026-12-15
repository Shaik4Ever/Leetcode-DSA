class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        s=0
        prev=nums[0]+nums[1]
        count=1
        for i in range(2,len(nums)-1,2):
            new=nums[i]+nums[i+1]
            if new==prev:
                count+=1
                continue
            else:
                break
        return count

            
            

        