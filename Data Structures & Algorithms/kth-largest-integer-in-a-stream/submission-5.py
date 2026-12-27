import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.queue = [-val for val in nums]
        self.k = k
        heapq.heapify(self.queue)



    def add(self, val: int) -> int:
        heapq.heappush(self.queue, -val)
        temp = []
        for _ in range(self.k):
            if not self.queue:
                return
            val = heapq.heappop(self.queue)
            temp.append(val)
        for num in temp:
            heapq.heappush(self.queue, num)
        return -val
        


