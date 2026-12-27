class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        hero={}
        for i in arr:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        zero=[]
        for i in hero:
            if hero[i] not in zero:
                zero.append(hero[i])
            else:
                return False
        return True                      
        