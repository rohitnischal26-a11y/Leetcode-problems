class Solution(object):
    def countCommas(self, n):
        if n<1000:
            return 0
        count=0    
        for i in range(1000,n+1):
            while i>=1000:
                count+=1
                i=i//1000
        return count        
