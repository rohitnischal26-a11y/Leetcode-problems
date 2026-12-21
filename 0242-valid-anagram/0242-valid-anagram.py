class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        hero={}
        for i in s:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        for i in t:
            if i in hero:
                hero[i]-=1
            else:
                return False
        for i in hero:
            if hero[i]!=0:
                return False
        return True                                        
        