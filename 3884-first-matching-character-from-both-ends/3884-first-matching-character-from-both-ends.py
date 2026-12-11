class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n=len(s)
        for i in range(len(s)):
            if n==1:
                return 0
            if s[i]==s[n-i-1]:
                return i
            
        return -1        
        