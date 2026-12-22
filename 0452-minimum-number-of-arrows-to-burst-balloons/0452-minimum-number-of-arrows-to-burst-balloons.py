class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort()
        pos=points[0]
        arrow=1
        for i in points[1:]:
            if pos[1]<i[0]:
                arrow+=1
                pos=i
            else:
                 pos = [i[0], min(pos[1], i[1])]
        return arrow