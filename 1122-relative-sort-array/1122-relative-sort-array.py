class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        """
        :type arr1: List[int]
        :type arr2: List[int]
        :rtype: List[int]
        """
        hero={}
        for i in arr1:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        zero=[]
        for i in arr2:
            if i in hero:
                while hero[i]>0:
                    zero.append(i)
                    hero[i]-=1
        hi=[]            
        for i in arr1:
            if i not in arr2:
                
                hi.append(i)
                hero[i]-=1
        hi.sort()
        return zero+hi                    

        