class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_sum = 0
        total = sum(nums)

        for i in range(len(nums)):
            if total - left_sum - nums[i] == left_sum:
                return i
            left_sum += nums[i]
            
        return -1
        
if __name__ == "__main__":
    a = Solution()
    result = a.pivotIndex([1,7,3,6,5,6])
    print(result)