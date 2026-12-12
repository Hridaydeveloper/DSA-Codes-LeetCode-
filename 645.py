class Solution(object):
    def findErrorNums(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        hashmap = {}
        a = -1
        b = -1
        for i in range(len(nums)):
            if nums[i] in hashmap:
                a = nums[i]
            hashmap[nums[i]] = i

        for n in range(1, len(nums) + 1):
            if n not in hashmap:
                b = n
                break

        return [a, b]
