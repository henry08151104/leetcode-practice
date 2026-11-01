class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)

        left = [1] * n
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]

        right = [1] * n
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]

        ans = []
        for i in range(len(left)):
            ans.append(left[i] * right[i])

        return ans

if __name__ == "__main__":
    a = Solution()
    result = a.productExceptSelf([1,2,3,4])
    print(result)