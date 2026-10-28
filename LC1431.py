class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        maxnum = max(candies)
        for i in range(len(candies)):
            if candies[i] + extraCandies >= maxnum:
                candies[i] = True
            else:
                candies[i] = False
        return candies


if __name__ == "__main__":
    a = Solution()
    result = a.kidsWithCandies([12,1,12], 10)
    print(result)