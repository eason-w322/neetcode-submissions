class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        results = []
        path = []
        n = len(nums)
        visited = set()

        def backtrack(i, path):
            if len(path) == n:
                results.append(path[:])
                return
            
            for i in range(0, n):
                if nums[i] in visited:
                    continue
                visited.add(nums[i])
                path.append(nums[i])
                backtrack(i+1, path)
                path.pop()
                visited.discard(nums[i])
        
        backtrack(0, path)
        return results
            