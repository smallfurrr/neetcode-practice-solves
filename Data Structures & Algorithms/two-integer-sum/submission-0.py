class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map = {}
        index1 = 0
        index2 = 0
        for index, value in enumerate(nums):
            difference = target - value

            if difference in num_map:
                index1 = num_map[difference]
                index2 = index
                
            num_map[value] = index
        return [index1, index2]