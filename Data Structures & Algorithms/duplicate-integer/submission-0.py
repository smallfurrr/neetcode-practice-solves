class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for index, item in enumerate(nums):
            seen.add(item)
            
            if len(seen) < (index + 1):
                return True
        return False