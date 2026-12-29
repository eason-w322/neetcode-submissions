class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        queue = [-s for s in stones]
        heapq.heapify(queue)
        while len(queue) >= 2:
            y = -heapq.heappop(queue)
            x = -heapq.heappop(queue)
            if x == y:
                continue
            if y > x:
                val = y - x
                heapq.heappush(queue, -val)
        if not queue:
            return 0
        else:
            return -queue[0]
            
