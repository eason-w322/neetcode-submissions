
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        results = []
        queue = []
        for x, y in points:
            queue.append((x*x + y*y, x, y))
        heapq.heapify(queue)
        for _ in range(k):
            dist, x, y = heapq.heappop(queue)
            results.append([x,y])
        return results