class Solution:
    def fairCandySwap(self, aliceSizes: list[int], bobSizes: list[int]) -> list[int]:

        alicesum=sum(aliceSizes)
        bobsum=sum(bobSizes)
        sb=set(bobSizes)
        diff=(alicesum-bobsum)//2
        for x in aliceSizes:
            y=x-diff
            if y in sb:
                return [x,y]