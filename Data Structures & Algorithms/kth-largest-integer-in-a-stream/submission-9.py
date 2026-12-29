import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.queue = [val for val in nums]
        self.deque = deque()
        self.k = k
        heapq.heapify(self.queue)
        while len(self.queue) > self.k:
            val = heapq.heappop(self.queue)
            self.deque.appendleft(val)


    def add(self, val: int) -> int:
        heapq.heappush(self.queue, val)
        if len(self.queue) > self.k:
            val = heapq.heappop(self.queue)
            #self.deque.appendleft(val)
        return self.queue[0]
        


