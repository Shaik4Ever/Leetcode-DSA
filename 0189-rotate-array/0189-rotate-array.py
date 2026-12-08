class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        #BruteForce
        # d=[]
        # k=k%len(nums)
        # l=len(nums)-k
        # for i in range(l,len(nums)):
        #     d.append(nums[i])
        # for i in range(len(nums)-k):
        #     d.append(nums[i])
        # for i in range(len(d)):
        #     nums[i]=d[i]

        #Optimal
        k=k%len(nums)
        left=0
        right=len(nums)-1
        while left<right:
            nums[left],nums[right]=nums[right],nums[left]
            left+=1
            right-=1
        l=0
        r=k-1
        while l<r:
            nums[l],nums[r]=nums[r],nums[l]
            l+=1
            r-=1
        left=k
        right=len(nums)-1
        while left<right:
            nums[left],nums[right]=nums[right],nums[left]
            left+=1
            right-=1