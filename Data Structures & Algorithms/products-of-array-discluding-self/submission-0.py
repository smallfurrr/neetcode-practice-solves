class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        prefix = [0] * n
        suffix = [0] * n

        # First item has no prefix
        # Last item has no suffix
        prefix[0] = 1
        suffix[n - 1] = 1

        for i in range(1, n):
            # The product of everything to the left of i
            prefix[i] = prefix[i - 1] * nums[i - 1]
       
       # End in range is exclusive, so this stops at 0
        for i in range(n - 2, -1, -1):
            # The product of everything to the right of i
            suffix[i] = suffix[i + 1] * nums[i + 1]
        
        for i in range(n):
            res[i] = suffix[i] * prefix[i]
        
        return res