class Solution(object):
    def buddyStrings(self, s, goal):
        """
        :type s: str
        :type goal: str
        :rtype: bool
        """
        if len(s)!=len(goal):
            return False
        if s==goal:
            if len(set(s))<len(s):
                return True
            else:
                return False
        zero=[]
        for i in range(len(s)):
            if s[i]!=goal[i]:
                zero.append(i)
        if len(zero)!=2:
            return False
        if (s[zero[0]]==goal[zero[1]] and s[zero[1]]==goal[zero[0]]):
            return True
        else:
            return False                               
        