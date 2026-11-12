class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ans = ""
        n = min(len(word1), len(word2))

        for i in range(n):
            ans += word1[i]
            ans += word2[i]

        ans += word1[n:] + word2[n:]

        return ans
        

if __name__ == "__main__":
    a = Solution()
    result = a.mergeAlternately("ab", "pqrs")
    print(result)