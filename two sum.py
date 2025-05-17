class Solution(object):
    def twoSum(self, nums, target):
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                if((nums[i]+nums[j]) == target):
                    return [i , j]
    

if __name__ == "__main__":
    a = Solution()
    result = a.twoSum([3,3], 6)
    print(result)