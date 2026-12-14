class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        right = len(nums) - 1
        left = len(nums) - 2

        while left >= 0:
            if nums[left] >= nums[right]:
                left -= 1
                right -= 1
            else:
                k = len(nums) - 1
                while nums[k] <= nums[left]:
                    k -= 1

                nums[left], nums[k] = nums[k], nums[left]
                nums[left + 1 : ] = reversed(nums[left + 1 :])

                return
        else:
            nums.sort()
        
