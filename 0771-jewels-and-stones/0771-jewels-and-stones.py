class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        count=0
        for i in stones:
            if i not in jewels:
                count+=0
            else:
                count+=1
        return count            
        