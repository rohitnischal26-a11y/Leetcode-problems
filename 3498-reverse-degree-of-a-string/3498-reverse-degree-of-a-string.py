class Solution(object):
    def reverseDegree(self, s):
        """
        :type s: str
        :rtype: int
        """
        count=0
        for i in range(len(s)):
            value=26-(ord(s[i])-ord("a"))
            count+=value*(i+1)
        return count    

        