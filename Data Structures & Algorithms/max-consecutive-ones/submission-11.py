class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
       best = 0
       start = 0

       for end in range(len(nums)):
        if nums[end] != 1:
            start = end + 1
        best = max(best, end - start + 1)

       return best 
