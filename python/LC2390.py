class Solution:
    def removeStars(self, s: str) -> str:
        ans = []
        for letter in s:
            if letter != "*":
                ans.append(letter)
            else:
                ans.pop()
        return "".join(ans)

if __name__ == "__main__":
    a = Solution()
    result = a.removeStars('erase*****')
    print(result)