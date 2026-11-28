class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        if len(stones)==1:
            return stones[0]
        stones.sort()
        while len(stones)>=2:
            x=stones[-1]
            y=stones[-2]
            if x==y:
                stones.pop()
                stones.pop()
            else:
                stones.pop()
                stones.pop()
                stones.append(x-y)
            stones.sort()
        if len(stones)==0:
            return 0
        return stones[0]

        