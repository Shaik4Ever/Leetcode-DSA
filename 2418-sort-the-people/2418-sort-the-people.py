class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        # d={}
        # for i in range(len(names)):
        #     d[names[i]]=heights[i]
        # return d

        # ans=[]
        # m=max(d.values)
        # for i in range(len(d)):
        # ans=[]
        arr=list(zip(heights,names))
        arr.sort(reverse=True)
        return [name for height,name in arr]

        

        