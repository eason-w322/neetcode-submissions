class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapping = {}
        mapping["2"] = "abc"
        mapping["3"] = "def"
        mapping["4"] = "ghi"
        mapping["5"] = "jkl"
        mapping["6"] = "mno"
        mapping["7"] = "pqrs"
        mapping["8"] = "tuv"
        mapping["9"] = "wxyz"

        results = []
        path = []

        if not digits:
            return []

        def backtrack(i):
            if len(path) == len(digits):
                results.append("".join(path[:]))
                return
            substring = mapping[digits[i]]
            for j in range(len(substring)):
                path.append(substring[j])
                backtrack(i+1)
                path.pop()
        
        backtrack(0)
        return results
