class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        # low=0
        # high=len(matrix)-1
        # while sr<=er:
        #     m=(sr+er)//2
        #     if matrix[mid]

        #     l=i[0]
        #     r=i[-1]
        #     if l<=target<=r:
        #         left=0
        #         right=len(i)-1
        #         while left<=right:
        #             mid=(left+right)//2
        #             if i[mid]==target:
        #                 return True
        #             elif i[mid]>target:
        #                 right=mid-1
        #             else:
        #                 left=mid+1
        #     else:
        #         continue
        # return False
        
        m=len(matrix[0]) #cols
        n=len(matrix) #rows
        l=0
        h=m*n-1

        while l<=h:
            mid=(l+h)//2
            r=mid//m
            c=mid%m
            element=matrix[r][c]
            if element==target:
                return True
            elif target>element:
                l=mid+1
            else:
                h=mid-1
        return False
