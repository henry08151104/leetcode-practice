class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        ans = 0
        
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            if len(seen) > ans:
                ans = len(seen)
        
        return ans
    

if __name__ == "__main__":
    ans = Solution()
    result = ans.lengthOfLongestSubstring("pwwkew")
    print(result)