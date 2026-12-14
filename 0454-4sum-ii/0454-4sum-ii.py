class Solution(object):
    def fourSumCount(self, nums1, nums2, nums3, nums4):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :type nums3: List[int]
        :type nums4: List[int]
        :rtype: int
        """
        freq={}
        count=0
        for i in nums1:
            for j in nums2:
                pos=i+j
                freq[pos]=freq.get(pos,0)+1
        for i in nums3:
            for j in nums4:
                pos=-(i+j)
                count+=freq.get(pos,0)
        return count

        


        