class Solution(object):
    def bulbSwitch(self, n):
        """
        :type n: int
        :rtype: int
        """
        open=0
        i=1
        while i*i<=n:
            open+=1
            i+=1
        return open
         

                
        