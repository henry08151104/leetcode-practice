class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        result = float
        newlist = nums1 + nums2
        newlist = sorted(newlist)
        if len(newlist) % 2 == 1:
            result = newlist[len(newlist) // 2]
        else:
            result = (newlist[int(len(newlist) / 2) - 1] + newlist[int(len(newlist) / 2)]) / 2

        return result


if __name__ == "__main__":
    ans = Solution()
    result = ans.findMedianSortedArrays([1,2], [3,4])
    print(result)