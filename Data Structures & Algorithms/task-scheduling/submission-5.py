class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        jobs = {}
        for task in tasks:
            jobs[task] = jobs.get(task, 0) + 1
        
        queue = []
        for job in jobs:
            heapq.heappush(queue, (-jobs[job], job))
        
        cool_down = deque()
        t = 0
        while queue or cool_down:
            while cool_down and cool_down[0][0] <= t:
                time, remaining, job = cool_down.popleft()
                heapq.heappush(queue, (-remaining, job))
            
            t += 1
            if queue:
                negative_remaining, job = heapq.heappop(queue)
                remaining = -negative_remaining
                remaining -= 1
                if remaining > 0:
                    cool_down.append([t+n, remaining, job])
            
        return t
        

