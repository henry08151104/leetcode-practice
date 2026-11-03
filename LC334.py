class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        first = float('inf')
        second = float('inf')
        for i in range(len(nums)):
            if nums[i] > second:
                return True
            elif nums[i] > first:
                second = nums[i]
            else:
                first = nums[i]
        return False


if __name__ == "__main__":
    ans = Solution()
    result = ans.increasingTriplet([1,2,3,4,5])
    print(result)