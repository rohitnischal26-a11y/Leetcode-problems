class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        """
        :type arr1: List[int]
        :type arr2: List[int]
        :rtype: List[int]
        """
        hero=[]
        zero=[]
        for i in range(len(arr2)):
            for j in range(len(arr1)):
                if arr1[j]==arr2[i]:
                    hero.append(arr2[i])
        for i in arr1:
            if i not in hero:
                zero.append(i)  
        zero.sort()              
        return hero+zero            
        