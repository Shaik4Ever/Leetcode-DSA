class Solution:
    def mySqrt(self, x: int) -> int:
        # count=1
        # while True:
        #     ans=count*count
        #     if ans==x:
        #         return count
        #     elif ans>x:
        #         return count-1
        #     else:
        #         count+=1 

        left=0
        right=x
        while left<=right:
            mid=(left+right)//2
            if mid*mid==x:
                return mid
            elif mid*mid>x:
                right=mid-1
            else:
                left=mid+1
        return right

        