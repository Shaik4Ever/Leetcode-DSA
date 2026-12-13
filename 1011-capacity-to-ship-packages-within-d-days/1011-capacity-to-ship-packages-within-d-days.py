class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left=max(weights)
        right=sum(weights)
        while left<=right:
            mid=(left+right)//2
            total=0
            count=1
            for i in weights:
                if total+i<=mid:
                    total+=i
                else:
                    count+=1
                    total=0
                    total+=i
            if count<=days:
                right=mid-1
            else:
                left=mid+1
        return right+1
                    

        