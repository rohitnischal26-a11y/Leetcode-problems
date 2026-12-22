class Solution(object):
    def findErrorNums(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        hero={}
        zero=[]
        for i in nums:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        for i in range(1,len(nums)+1):
            if i in hero and hero[i]>1:
                zero.append(i)
        for i in range(1,len(nums)+1):
            if i not in hero:
                zero.append(i)
        return zero                            

        


        