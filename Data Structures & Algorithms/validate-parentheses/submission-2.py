from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if s[i] == '(' or s[i] == '{' or s[i] == '[':
                stack.append(s[i])
            elif not stack and (s[i] == ')' or s[i] == '}' or s[i] == ']'):
                return False
            
            elif s[i] == ')':
                last = stack.pop()
                if last != '(':
                    return False
            
            elif s[i] == '}':
                last = stack.pop()
                if last != '{':
                    return False
            
            elif s[i] == ']':
                last = stack.pop()
                if last != '[':
                    return False
        if not stack:
            return True
        
        return False
            
                
        