# The isBadVersion API is already defined for you.
def isBadVersion(version: int) -> bool:
    if version==bad:
        return True


class Solution:
    def firstBadVersion(self, n: int) -> int:
        # for i in range(1,n+1):
        #     if isBadVersion(i)==True:
        #         return i
        left=0
        right=n
        while left<=right:
            mid=(left+right)//2
            if isBadVersion(mid)==True:
                right=mid-1
            else:
                left=mid+1
        return left

        