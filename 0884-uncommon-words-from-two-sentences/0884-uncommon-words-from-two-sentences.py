class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: List[str]
        """
        s1=s1.split()
        s2=s2.split()
        hero={}
        hello={}
        zero=[]
        for i in s1:
            if i not in hero:
                hero[i]=1
            else:
                hero[i]+=1
        for i in s2:
            if i not in hello:
                hello[i]=1
            else:
                hello[i]+=1        
        for i in s1:
            if hero[i]==1 and i not in s2:
                zero.append(i)        
        for i in s2:
            if hello[i]==1 and i not in s1:
                zero.append(i)
        return zero        


        