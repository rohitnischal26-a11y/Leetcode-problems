class Solution(object):
    def lemonadeChange(self, bills):
        """
        :type bills: List[int]
        :rtype: bool
        """
        hero={5:0,10:0,20:0}
        for i in bills:
            if i==5:
                hero[5]+=1
            elif i==10:
                if hero[5]>=1:
                    hero[5]-=1
                    hero[10]+=1
                else:
                    return False
            elif i==20:
                if hero[5]>=1 and hero[10]>=1:
                    hero[5]-=1
                    hero[10]-=1
                    hero[20]+=1
                elif hero[5]>=3:

                    hero[5]-=3  
                    hero[20]+=1  
                else:
                    return False
        return True                              
        