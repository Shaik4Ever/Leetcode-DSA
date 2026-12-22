class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        # intervals.sort()
        # pos=intervals[0]
        # count=0
        # for i in intervals[1:]:
        #     if pos[1]>i[0]:
        #         count+=1
        #         if i[1] < pos[1]:
        #             pos = i
        #     else:
        #         pos=i

        # return count   

        intervals.sort(key=lambda x:x[1])
        count=0
        end=intervals[0][1]
        for start,e in intervals[1:]:
            if start>=end:
                end=e
            else:
                count+=1
        return count     