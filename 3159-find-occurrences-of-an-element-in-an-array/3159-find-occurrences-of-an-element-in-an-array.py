class Solution:
    def occurrencesOfElement(self, nums: List[int], queries: List[int], x: int) -> List[int]:
        hashmap={
            x:[]
        }
        for i in range(len(nums)):
            if nums[i]==x:
                hashmap[x].append(i)
        # return hashmap

        ans=[]
        array=hashmap[x]
        # return array
        for i in queries:
            if i>len(array):
                ans.append(-1)
            else:
                ans.append(array[i-1])
        return ans

        