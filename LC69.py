class Solution(object):
    def mySqrt(self, x: int):
        a = 0
        while ((a * a) <= x):
            a += 1
        return a - 1
    

if __name__ == "__main__":
    a = Solution()
    result = a.mySqrt(4)
    print(result)