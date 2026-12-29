class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        """
        :type paragraph: str
        :type banned: List[str]
        :rtype: str
        """
        hero= re.findall(r'[a-z]+', paragraph.lower())
        zero={}
        for i in range(len(hero)):
            word=""
            for j in hero[i]:
                if j.isalpha():
                    word+=j
            hero[i]=word
        for i in hero:
            if i not in zero:
                zero[i]=1
            else:
                zero[i]+=1

        maxi=0
        ans=""
        for i in zero:
            if i not in banned:
                if zero[i]>maxi:
                    maxi=zero[i]
                    ans=i
        return ans            

        
        