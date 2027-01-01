from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)
        c=Counter(nums)
        for k,v in c.items():
            if v>(n//2):
                return k
                

        