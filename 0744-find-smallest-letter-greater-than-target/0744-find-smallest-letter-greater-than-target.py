class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        left=0
        right=len(letters)-1
        while left<=right:
            mid=(left+right)//2
            o=ord(letters[mid])
            if o>ord(target):
                right=mid-1
            else :# o<=ord(target):
                left=mid+1
        return letters[left % len(letters)]
            
        