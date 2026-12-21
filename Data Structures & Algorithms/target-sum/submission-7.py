class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}
        n = len(nums)
        def solve(i, goal):
            if goal == target and i == n:
                return 1
            if goal != target and i == n:
                return 0
            
            if (i, goal) in memo:
                return memo[(i, goal)]
            
            result = solve(i+1, goal - nums[i]) + solve(i + 1, goal + nums[i])
            memo[(i, goal)] = result
            return result
        
        return solve(0, 0)
                
                
        

        

