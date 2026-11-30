class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        h=0
        for i in range(len(nums)):
            if nums[i]!=val:
                nums[h]=nums[i]
                h+=1
        return h        

        