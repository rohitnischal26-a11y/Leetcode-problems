class Solution(object):
    def repeatedNTimes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)//2
        hero={}
        for i in nums:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        for i in hero:
            if hero[i]==n:
                return i            
        