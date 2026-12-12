class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        results = []
        path = []
        candidates.sort()

        n = len(candidates)

        def backtrack(i, remaining):
            if remaining == 0:
                results.append(path[:])
                return
            if remaining < 0:
                return
            
            for j in range(i, n):
                if j > i and candidates[j] == candidates[j-1]:
                    continue
                path.append(candidates[j])
                backtrack(j+1, remaining - candidates[j])
                path.pop()
        
        backtrack(0, target)
        return results
