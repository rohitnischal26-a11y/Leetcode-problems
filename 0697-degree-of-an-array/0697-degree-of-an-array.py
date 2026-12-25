class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hero={}
        for i in nums:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        maxim=0
        for i in hero:
            if hero[i]>maxim:
                maxim=hero[i]
        ans=len(nums)
        for i in hero:
            if hero[i]==maxim:
                zero=[]
                for j in range(len(nums)):
                    if nums[j]==i:
                        zero.append(j)
                count=zero[-1]-zero[0]+1
                if count<ans:
                    ans=count        
       
        return ans            

        