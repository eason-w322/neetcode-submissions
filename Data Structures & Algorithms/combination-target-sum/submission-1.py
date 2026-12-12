class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        path = []
        n = len(nums)

        def backtrack(i, remaining):
            if remaining == 0:
                results.append(path[:])
                return 
            elif remaining < 0:
                return
            
            for i in range(i, n):
                path.append(nums[i])
                backtrack(i, remaining - nums[i])
                path.pop()
        
        backtrack(0, target)
        return results