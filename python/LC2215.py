class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)
        # 不用差集版本
        # list1 = []
        # list2 = []
        # for num in set1:
        #     if num not in set2:
        #         list1.append(num)
        # for num in set2:
        #     if num not in set1:
        #         list2.append(num)
        # return [list1, list2]

        return [list(set1 - set2), list(set2 - set1)]




if __name__ == "__main__":
    a = Solution()
    result = a.findDifference([1, 2, 3, 3], [1, 1, 2, 2])
    print(result)