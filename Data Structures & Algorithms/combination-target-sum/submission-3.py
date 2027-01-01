class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        path = []
        n = len(nums)
        
        def backtrack(i, target):
            if sum(path) == target:
                results.append(path[:])
                return
            if sum(path) > target:
                return
            
            for i in range(i, n):
                path.append(nums[i])
                backtrack(i, target)
                path.pop()
        
        backtrack(0, target)
        return results