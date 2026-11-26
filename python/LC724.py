class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_list = [0]
        right_list = [0]

        for i in range(len(nums) - 1):
            left_list.append(left_list[i] + nums[i])
            right_list.append(right_list[i] + nums[len(nums) - 1 - i])

        right_list = right_list[::-1]

        for i in range(len(left_list)):
            if left_list[i] == right_list[i]:
                return i
            
        return -1

if __name__ == "__main__":
    a = Solution()
    result = a.pivotIndex([1,2,3])
    print(result)