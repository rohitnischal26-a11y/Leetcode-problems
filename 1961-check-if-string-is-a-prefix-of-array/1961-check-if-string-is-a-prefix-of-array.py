class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        hero=""
        for i in words:
            hero+=i
            if hero==s:
                return True
            if len(hero)>len(s):
                return False
        return False                    
                                
        