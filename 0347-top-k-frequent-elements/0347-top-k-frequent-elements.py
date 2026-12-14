from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #O(nlogn)
        # c=Counter(nums)
        # d=dict(c)
        # final=[]
        # for i in range(k):
        #     m=max(d.values())
        #     for key,value in list(d.items()):
        #         if value==m:
        #             final.append(key)
        #             d.pop(key)
        #             break
        # return final


        #O(n)
        # count={}
        # freq=[[] for i in range(len(nums)+1)]
        # for i in nums:
        #     count[i]=1+count.get(i,0)
        # for key,value in count.items():
        #     freq[value].append(key)
        # res=[]
        # for i in range(len(freq)-1,0,-1):
        #     for num in freq[i]:
        #         res.append(num)
        #         if len(res)==k:
        #             return res


        ans=[]
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in range(k):
            m=max(d,key=d.get)
            ans.append(m)
            del d[m]
        return ans

