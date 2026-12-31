class Solution(object):
    def intersect(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        hero={}
        zero=[]
        for i in nums1:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        for i in nums2:
            if i in hero and hero[i]>0:
                hero[i]-=1
                zero.append(i)  
        return zero                 
        