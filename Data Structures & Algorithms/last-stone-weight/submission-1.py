class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = stones[:]
        heapq.heapify_max(max_heap)

        while len(max_heap) > 1:
            stone1 = heapq.heappop_max(max_heap)
            stone2 = heapq.heappop_max(max_heap)

            if stone2 < stone1:
                new_stone = stone1 - stone2
                heapq.heappush_max(max_heap, new_stone)

        result = 0 if len(max_heap) == 0 else max_heap[0]

        return result




