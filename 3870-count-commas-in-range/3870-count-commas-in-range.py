class Solution(object):
    def countCommas(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n<1000:
            return 0

        count=0
        for i in range(1000,n+1):
            hi=i
            while hi>=1000:
                count+=1
                hi=hi//1000
        return count


                
        