class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hero=[]
        for i in nums:
            if i not in hero:
                hero.append(i)
        for i in range(len(hero)):
            nums[i]=hero[i]        
        return len(hero)   
        