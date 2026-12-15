class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        from collections import Counter
        c=Counter(nums)
        for i in range(len(nums)):
            if nums[i]%2==0 and c[nums[i]]==1:
                return nums[i]
        return -1

        