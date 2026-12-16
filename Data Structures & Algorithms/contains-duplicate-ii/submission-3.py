class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        seen = {}

        for i in range(len(nums)):
            # The number already exists in map
            # Check the distance between indexes is less than or eq k
            if nums[i] in seen and i - seen[nums[i]] <=k:
                return True

            # Store the number with the index if no match found
            seen[nums[i]] = i

        return False