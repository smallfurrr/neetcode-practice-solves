class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        store = dict.fromkeys(range(1, len(nums) + 1), 0)

        for num in nums:
            store[num] = store[num] + 1
        
        result = [k for k, v in store.items() if v == 0]

        return result