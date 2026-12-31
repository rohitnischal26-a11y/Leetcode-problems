class Solution(object):
    def intersection(self, nums):
        """
        :type nums: List[List[int]]
        :rtype: List[int]
        """
        hero={}
        zero=[]
        for i in nums[0]:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        for i in range(1,len(nums)):
            seen=set()
            for j in range(len(nums[i])):
                if nums[i][j] in hero and nums[i][j] not in seen:
                    hero[nums[i][j]]+=1
                    seen.add(nums[i][j])
                    
        for i in hero:
            if hero[i]==len(nums):
                zero.append(i)
        return sorted(zero)        
                
        return zero        

        