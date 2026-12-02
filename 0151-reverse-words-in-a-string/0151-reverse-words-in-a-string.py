class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        h=s.split()
        words=""
        for i in range(len(h)-1,-1,-1):
            words+=h[i]
            if i!=0:
                words+=" "
        return words   
        