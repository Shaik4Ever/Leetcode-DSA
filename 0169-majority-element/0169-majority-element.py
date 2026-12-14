class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)
        hashmap={}
        for i in nums:
            hashmap[i]=hashmap.get(i,0)+1
        for k,v in hashmap.items():
            if v>n//2:
                return k
        