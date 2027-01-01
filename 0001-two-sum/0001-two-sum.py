class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap={}
        for i in range(len(nums)):
            if nums[i] in hashmap:
                return [hashmap[nums[i]],i]
            else:
                diff=target-nums[i]
                hashmap[diff]=i

        