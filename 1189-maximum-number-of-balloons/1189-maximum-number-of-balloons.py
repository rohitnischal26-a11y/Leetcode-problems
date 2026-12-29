class Solution(object):
    def maxNumberOfBalloons(self, text):
        """
        :type text: str
        :rtype: int
        """
        hero={}
        zero="balon"
        for i in zero:
            hero[i]=0
        for i in range(len(zero)):
            for j in range(len(text)):
                if zero[i]==text[j]:
                    hero[zero[i]]+=1
        if hero["b"]<1 or hero["a"]<1 or hero["l"]<2 or hero["o"]<2 or hero["n"]<1:
            return 0
        count = []

        for i in zero:
            if i == 'l' or i == 'o':
                count.append(hero[i] // 2)
            else:
                count.append(hero[i])   
        return  min(count)         



        