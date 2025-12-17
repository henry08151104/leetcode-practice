class Solution:
    def removeElement(self, nums, val: int) -> int:
        k = 0
        
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k

if __name__ == "__main__":
    ans = Solution()
    result = ans.removeElement([3,2,2,3], 3)
    print(result)