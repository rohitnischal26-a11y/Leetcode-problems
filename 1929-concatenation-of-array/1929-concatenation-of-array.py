class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        hero=[]
        for i in nums:
            hero.append(i)
        return nums+hero    
        