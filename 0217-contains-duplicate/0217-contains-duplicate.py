class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        h={}
        for i in nums:
            h[i]=h.get(i,0)+1
        for k,v in h.items():
            if v>=2:
                return True
            else:
                continue
        return False
        