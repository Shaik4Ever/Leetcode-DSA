class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # ans=[]
        # for i in range(len(interval)):
        #     a1=interval[i]
        #     for j in range(i+1,len(interval)):
        #         a2=interval[i]
        #         if a1[1]>a2[0]:
        #             ans.append([a1[0],a2[1]])
        intervals.sort()
        res=[intervals[0]]
        for i in intervals:
            if res[-1][1]<i[0]:
                res.append(i)
            else:
                res[-1][1]=max(i[1],res[-1][1])
        return res