class Solution(object):
    def targetIndices(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hero=[]
        nums.sort()
        for i in range(len(nums)):
            if nums[i]==target:
                hero.append(i)
        return hero        
        