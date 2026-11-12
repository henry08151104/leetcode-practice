class Solution(object):
    def isPalindrome(self, x):
        return str(x)[::-1] == str(x)

if __name__ == "__main__":
    ans = Solution()
    result = ans.isPalindrome(10)
    print(result)