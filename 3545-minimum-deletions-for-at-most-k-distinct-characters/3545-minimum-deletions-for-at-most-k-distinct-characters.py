class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        hero={}
        for i in s:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        if len(hero)<=k:
            return 0
        
        values=sorted(hero.values())
        count=0

        for i in range(len(hero)-k):
            count+=values[i]
        return count    

        