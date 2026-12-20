class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        result = []

        for num, freq in count.items():
            if len(result) < k:
                heapq.heappush(result, (freq, num))
            else:
                heapq.heappushpop(result, (freq, num))

        return [num for _, num in result] 