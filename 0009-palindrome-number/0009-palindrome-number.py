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
            total=digit+total*10
            h//=10
        if total==x:
            return True
        else:
            return False        
        