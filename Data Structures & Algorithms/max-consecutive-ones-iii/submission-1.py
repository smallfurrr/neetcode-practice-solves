class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        best = 0
        start = 0
        zeroes = 0

        for end in range(len(nums)):
            if nums[end] == 0:
                zeroes += 1
            
            while zeroes > k:
                # We need to start dumping from left
                if nums[start] == 0:
                    zeroes -= 1
                start += 1

            best = max(best, end - start + 1)
            
        return best