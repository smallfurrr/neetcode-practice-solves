class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Count the numbers and frequency first so they can go into the buckets later
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        # Create the freq buckets for the counts from 1 to n (length of nums)
        # Each bucket has to be a list for numbers with the same freq
        # [[], [], []...]
        buckets = [[] for _ in range(len(nums) + 1)]

        # Fill the buckets using count
        # Each bucket's index = frequency count
        
        for num, freq in count.items():
            buckets[freq].append(num)
        
        # Walk backwards from right to left (highest count to lowest count)
        # Adding nums from buckets to results until k is reached
        results = []
        for freq in range(len(buckets) - 1, 0, -1):
            # Inner loop for the nums within each freq bucket
            for n in buckets[freq]:
                results.append(n)
                
                if len(results) == k:
                    return results
        