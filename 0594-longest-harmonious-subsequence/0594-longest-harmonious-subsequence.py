class Solution(object):
    def findLHS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hi=sorted(nums)
        count=[]

        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if abs(hi[i]-hi[j])==1:
                    count.append(j-i+1)
                elif abs(hi[i]-hi[j])>1:
                    break  
        maxi=0              
        for i in count:
            if i>maxi:
                maxi=i
        return maxi        

        