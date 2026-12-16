class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        closest = []

        for point in points:
            # Get the Euclidean distance
            dist = point[0]**2 + point[1]**2
            # Push into a max_heap (largest first)
            heapq.heappush_max(closest, [dist, point])
            # if heap length > k, pop the first element
            if len(closest) > k:
                heapq.heappop_max(closest)
        
        result = [point for dist, point in closest]

        return result