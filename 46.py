class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        n = 1
        for i in range(len(nums)):
            n = n * (i + 1)
        nums.sort()
        stack = []
        stack.append(nums[:])

        while n > 1:
            l = len(nums) - 2
            r = len(nums) - 1

            while l >= 0:
                if nums[l] >= nums[r]:
                    l -= 1
                    r -= 1
                else:
                    k = len(nums) - 1

                    while nums[k] <= nums[l]:
                        k -= 1

                    nums[l], nums[k] = nums[k], nums[l]
                    nums[l + 1 : ] = reversed(nums[l + 1 : ])

                    stack.append(nums[:])
                    break
            n -= 1

        return stack
        
