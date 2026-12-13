class Solution(object):
    def countCommas(self, n):
        count = 0

        for i in range(1000, n + 1):
            a = str(i)
            count += (len(a) - 1) // 3

        return count