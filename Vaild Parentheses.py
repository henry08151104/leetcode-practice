class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            "(": ")",
            "{": "}",
            "[": "]"
        }
        for symbol in s:
            if symbol in pairs:
                stack.append(symbol)
            elif len(stack) == 0 or symbol != pairs[stack.pop()]:
                return False

        return len(stack) == 0
            
if __name__ == "__main__":
    a = Solution()
    result = a.isValid("()[{}]")
    print(result)