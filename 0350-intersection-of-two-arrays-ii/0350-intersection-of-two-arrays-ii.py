from collections import Counter
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        c1=Counter(nums1)
        c2=Counter(nums2)
        ans=[]
        l1=len(nums1)
        l2=len(nums2)
        if l2<l2:
            for i in nums2:
                if i in c1 and c1[i]!=0:
                    ans.append(i)
                    c1[i]-=1
        else:
            for i in nums1:
                if i in c2 and c2[i]!=0:
                    ans.append(i)
                    c2[i]-=1
        return ans

                