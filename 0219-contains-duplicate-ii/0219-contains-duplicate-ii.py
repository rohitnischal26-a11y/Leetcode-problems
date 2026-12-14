class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        hero={}
        for i in range(len(nums)):
            if nums[i] in hero:
                if abs(i-hero[nums[i]])<=k:
                    return True
            hero[nums[i]]=i
        return False                      
        