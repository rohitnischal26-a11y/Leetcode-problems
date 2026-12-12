class Solution(object):
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        for i in range(len(nums)):
            count=0
            n=nums[i]
            while n>0:
                digit=n%10
                count+=digit
                n//=10
            if count==i:
                return i    
        return -1            


        