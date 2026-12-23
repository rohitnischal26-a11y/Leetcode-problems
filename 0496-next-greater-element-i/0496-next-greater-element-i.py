class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        hero=[]
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i]==nums2[j]:
                    z=nums2[j]
                    for k in range(j+1,len(nums2)):
                        if nums2[k]>z:
                            hero.append(nums2[k])
                            break
                    else:

                        hero.append(-1)    
        return hero             


        