class Solution(object):
    def findWords(self, words):
        """
        :type words: List[str]
        :rtype: List[str]
        """
        hero=["qwertyuiop","asdfghjkl","zxcvbnm"]
        zero=[]
        for i in words:
            word=i.lower()
            for row in hero:
                flag=True
                for j in word:
                    if j not in row:
                        flag=False
                        break

                if flag==True:
                    zero.append(i)        
                        
                
            
        return zero                          


    
        