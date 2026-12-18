class Solution(object):
    def numIdenticalPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hero={}
        count=0
        for i in nums:
            if i not in hero:
                hero[i]=1
            else:
                count+=hero[i]
                hero[i]+=1
        return count          
            

        