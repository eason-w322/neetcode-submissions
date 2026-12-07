class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        def solve(remaining):
            if remaining == "":
                return True
            if remaining in memo:
                return memo[remaining]
            
            
            candidates = []
            for word in wordDict:
                length = len(word)
                if word == remaining[0:length]:
                    candidates.append(remaining[length:])
            if not candidates:
                return False
            
            result = any(solve(i) for i in candidates)
            memo[remaining] = result
            return result
            
        
        return solve(s)


