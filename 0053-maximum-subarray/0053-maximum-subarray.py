class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maximum=nums[0]
        count=nums[0]
        for i in range(1,len(nums)):
            if count+nums[i]>nums[i]:
                count=count+nums[i]
            else:
                count=nums[i]

            if count>maximum:
                maximum=count
        return maximum                
        