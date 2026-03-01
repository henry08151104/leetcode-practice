class Solution(object):
    def climbStairs(self, n: int) -> int:
        result = [1, 2]
        if n == 0:
            return 0
        elif n <= 2:
            return result[n - 1]
        else:
            i = 3
            for i in range(i , n + 1):
                result.append(result[i - 2] + result[i - 3])
            return result[n - 1]

if __name__ == "__main__":
    a = Solution()
    result = a.climbStairs(6)
    print(result)

