class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        limit = k
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        count_list = [(val, key) for key, val in count.items()]
        result = []

        for item in count_list:
            if len(result) < k:
                heapq.heappush(result, item)
            else:
                heapq.heappushpop(result, item)
        return [v for k, v in result] 