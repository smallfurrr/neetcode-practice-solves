class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        map = {}

        for i in range(len(nums)):
            # The number already exists in map
            if nums[i] in map and i - map[nums[i]] <=k:
                return True

            # Store the number with the index if no match found
            map[nums[i]] = i

        return False