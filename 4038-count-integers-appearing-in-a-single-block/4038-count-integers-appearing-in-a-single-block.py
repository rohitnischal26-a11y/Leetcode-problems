class Solution(object):
    def countSpecialIntegers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen = set()
        invalid = set()

        for i in range(1, len(nums)):
            if nums[i] != nums[i-1]:
                seen.add(nums[i-1])

            if nums[i] in seen:
                invalid.add(nums[i])

        return len(set(nums) - invalid)
        