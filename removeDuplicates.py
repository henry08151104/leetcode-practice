class Solution:
    def removeDuplicates(self, nums) -> int:
        left = 0
        right = 0

        for right in range(len(nums)):
            if right > 0 :
                if nums[right] != nums[left]:
                    left += 1
                    nums[left] = nums[right]
        
        return left + 1


if __name__ == "__main__":
    ans = Solution()
    result = ans.removeDuplicates([0,0,1,1,1,2,2,3,3,4])
    print(result)
