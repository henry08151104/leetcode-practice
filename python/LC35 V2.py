class Solution:
    def searchInsert(self, nums, target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if target == nums[mid]:
                return mid
            if target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        return left

if __name__ == "__main__":
    ans = Solution()
    result = ans.searchInsert([1,3,5,6], 7)
    print(result)