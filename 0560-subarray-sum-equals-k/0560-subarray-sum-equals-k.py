class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # count=0
        # for i in range(len(nums)):
        #     sum=0
        #     for j in range(i,len(nums)):
        #         sum+=nums[j]
        #         if sum>k:
        #             break
        #         if sum==k:
        #             count+=1
        # return count
        d={0:1}
        prefix=0
        count=0
        for i in nums:
            prefix+=i
            requiredsum=prefix-k
            if requiredsum in d:
                count += d[requiredsum]
            d[prefix]=d.get(prefix,0)+1
        return count                

        