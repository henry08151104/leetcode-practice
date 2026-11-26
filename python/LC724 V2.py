class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_list = [0]
        total = sum(nums)

        for i in range(len(nums)):
            left_list.append(left_list[i] + nums[i])
            if total - left_list[i] - nums[i] == left_list[i]:
                return i
            
        return -1
        

if __name__ == "__main__":
    a = Solution()
    result = a.pivotIndex([2,1,-1])
    print(result)