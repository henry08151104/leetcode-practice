class Solution:
    def isAnagram(self, s: str, t: str):
        d = {}
        if len(s) != len(t):
            return False
        else:
            for i in range(len(s)):
                if s[i] in d:
                    d[s[i]] += 1
                else:
                    d[s[i]] = 1

            for j in range(len(t)):
                if t[j] not in d:
                    return False
                else:
                    d[t[j]] -= 1

            for k in d:
                if d[k] != 0:
                    return False

            return True


if __name__ == "__main__":
    ans = Solution()
    result = ans.isAnagram(s="rat", t="car")
    print(result)
