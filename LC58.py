class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.split()
        s = s[::-1]
        return len(s[0])
            
if __name__ == "__main__":
    ans = Solution()
    result = ans.lengthOfLastWord("   fly me   to   the moon  ")
    print(result)