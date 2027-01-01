class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        path = []
        n = len(nums)
        
        def backtrack(i, target):
            if target == 0:
                results.append(path[:])
                return
            if target < 0:
                return
            
            for i in range(i, n):
                path.append(nums[i])
                backtrack(i, target-nums[i])
                path.pop()
        
        backtrack(0, target)
        return results