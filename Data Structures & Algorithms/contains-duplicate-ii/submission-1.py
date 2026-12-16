class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        for i, num in enumerate(nums):
            r = i + 1
            for i in range(k):
                if r < len(nums) and num == nums[r]:
                        return True
                r += 1
                
        return False
