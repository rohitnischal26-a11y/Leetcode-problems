class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        hero={}
        for i in s:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        count=0    
        odd=False    
        for i in hero:
            
            if hero[i]%2==0:
                
                count+=hero[i]
            else:
                count+=hero[i]-1
                odd=True
        if odd==True:
            count+=1        
        return count        
    
        

        
        