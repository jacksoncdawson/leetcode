class Solution:
    def pivotIndex(self, nums: List[int]) -> int:

        left = 0
        right = sum(nums[1:len(nums)])

        for i in range(len(nums) - 1):

            if left == right:
                return i
            else:
                left += nums[i]
                right -= nums[i+1]

        return len(nums) - 1 if left == right else -1
