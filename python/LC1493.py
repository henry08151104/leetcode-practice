class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zero_count = 0
        max_len = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
                while zero_count > 1:
                    if nums[left] == 0:
                        zero_count -= 1
                    left += 1

            cur_len = right - left # 一定要刪一個元素所以長度與1004相比少1
            if cur_len > max_len:
                max_len = cur_len
        return max_len

if __name__ == "__main__":
    ans = Solution()
    result = ans.longestSubarray([1,1,0,1])
    print(result)