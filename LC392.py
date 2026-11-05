class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s_pointer = 0
        t_pointer = 0
        while s_pointer < len(s) and t_pointer < len(t):
            if t[t_pointer] == s[s_pointer]:
                s_pointer += 1
            t_pointer += 1
        return s_pointer == len(s)

if __name__ == "__main__":
    ans = Solution()
    result = ans.isSubsequence("", "ahbgdc")
    print(result)
