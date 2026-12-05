class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hero={}
        result=[]
        for i in nums:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
            if 2>=hero[i]:
                result.append(i)
        nums[:]=result
        return len(nums)                 
        