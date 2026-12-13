import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left=1
        right=max(piles)
        ans=0
        while left<=right:
            mid=(left+right)//2
            total=0
            for i in piles:
                total+=math.ceil(i/mid)
            if total<=h:
                ans=mid
                right=mid-1
            else:
                left=mid+1


        return left #or return right+1 both works

        