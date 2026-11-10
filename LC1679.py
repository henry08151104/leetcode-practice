class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        right = len(nums) - 1
        count = 0
        while left < right:
            if (nums[left] + nums[right]) == k:
                left += 1
                right -= 1
                count += 1
            elif (nums[left] + nums[right]) < k:
                left += 1
            else:
                right -= 1
        return count

if __name__ == "__main__":
    a = Solution()
    result = a.maxOperations([3, 1, 3, 4, 3], 6)
    print(result)