class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        # Array might only have 0
        best = 0
        start = 0
        zeroes = 0

        for end in range(len(nums)):
            if nums[end] == 0:
                zeroes += 1
            # If no of 0s in the window exceed k, time to shrink window
            while zeroes > k:
                # If no at start of window is 0, remove from zeroes count
                if nums[start] == 0:
                    zeroes -= 1
                # Shrink the window
                start += 1

            best = max(best, end - start + 1)
        return best