class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        hero={}
        for i in range(len(nums)):
            hero[nums[i]]=i
        for i in operations:
            old=i[0]
            new=i[1]
            index=hero[old]
            nums[index]=new 

            hero[new]=index
            del hero[old]
        return nums    

        

        