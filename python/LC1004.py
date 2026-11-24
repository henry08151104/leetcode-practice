class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        max_len = 0
        zero_count = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            cur_len = right - left + 1
            if cur_len > max_len:
                max_len = cur_len
        return max_len
    
if __name__ == "__main__":
    ans = Solution()
    result = ans.longestOnes([1,1,1,0,0,0,1,1,1,1,0], 2)
    print(result)