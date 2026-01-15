class Solution:
    def searchInsert(self, nums, target: int) -> int:
        for i in nums:
            if i == target or i > target:
                return nums.index(i)

        return len(nums)

if __name__ == "__main__":
    ans = Solution()
    result = ans.searchInsert([1,3,5,6], 7)
    print(result)