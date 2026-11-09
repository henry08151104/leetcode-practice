class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1 
        max_area = 0
        while left < right:
            new_area = (right - left) * min(height[left], height[right])
            max_area = max(new_area, max_area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
                
        return max_area

if __name__ == "__main__":
    ans = Solution()
    result = ans.maxArea([1,8,6,2,5,4,8,3,7])
    print(result)