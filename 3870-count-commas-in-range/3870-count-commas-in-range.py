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
            h=str(i)
            count+=(len(h)-1)//3
        return count    


                
        