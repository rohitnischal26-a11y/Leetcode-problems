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
        for i in arr:
            if i not in zero:
                zero.append(i)        
        for i in range(len(zero)):
            for j in range(i+1,len(zero)):
                if hero[zero[i]]==hero[zero[j]]:
                    return False
        return True            
        