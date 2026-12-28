class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hero={}
        for i in range(len(nums)):
            if nums[i] not in hero:
                hero[nums[i]]=i
        zero=[]
        
        for i in range(len(nums)):
            if target-nums[i] in hero:
                j=hero[target-nums[i]]
                if i!=j:
                    zero.append(i)
                    zero.append(j)
                    return zero                

        