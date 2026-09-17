class Solution:
    def moveZeroes(self, nums):
        slow = 0
        fast = 0
        temp = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                temp = nums[slow]
                nums[slow] = nums[fast]
                nums[fast] = temp
                slow += 1
        return nums


if __name__ == "__main__":
    ans = Solution()
    result = ans.moveZeroes([0, 1, 0, 3, 12])
    print(result)
