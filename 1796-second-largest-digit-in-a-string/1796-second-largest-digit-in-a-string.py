class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        hero=[]
        for i in s:
            if i.isdigit():
                hero.append(int(i))
               
        zero=sorted(hero)
        hi=[]
        for i in zero:
            if i not in hi:
                hi.append(i)
        if len(hi) < 2:
            return -1
        else:
            return hi[-2]                    
        