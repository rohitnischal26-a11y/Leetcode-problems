class Solution(object):
    def distributeCandies(self, candyType):
        """
        :type candyType: List[int]
        :rtype: int
        """
        hero={}
        for i in  candyType:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        return min(len(hero),len(candyType)//2)


        