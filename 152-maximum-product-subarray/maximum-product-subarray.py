class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        prefix = 1
        suffix = 1
        maxi = nums[0]
        for i in range(n):
            if prefix == 0:
                prefix = 1
            if suffix == 0:
                suffix = 1
            prefix *= nums[i]
            suffix *= nums[n - i - 1]
            maxi = max(maxi, prefix, suffix)
        return maxi