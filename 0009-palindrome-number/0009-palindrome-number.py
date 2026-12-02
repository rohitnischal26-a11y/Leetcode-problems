class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        total=0
        h=x
        while h>0:
            digit=h%10
            total=total*10+digit
            h//=10
        if x==total:
            return True
        else:
            return False        
        