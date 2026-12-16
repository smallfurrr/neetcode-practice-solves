class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right: 
            total = numbers[left] + numbers[right]
            # If sum > target, decrease right pointer
            if total > target:
                right -= 1 
            # If sum < target, increase left pointer
            elif total < target:
                left += 1
            else:
                return [left + 1, right + 1]
        
