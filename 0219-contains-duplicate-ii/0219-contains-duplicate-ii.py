class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        h={}
        for i in range(len(nums)):
            if nums[i] not in h :
                h[nums[i]]=[i]
            else:
                h[nums[i]].append(i)
        # return h

        for key,val in h.items():
            if len(val)==1:
                continue
            else:
                for i in range(len(val)-1):
                    n1=val[i]
                    n2=val[i+1]
                    if n2-n1 > k:
                        continue
                    else:
                        return True
        return False

            