class Solution(object):
    def merge(self, nums1, m, nums2, n):
        if len(nums1) == 0:
            for i in range(n):
                nums1.append(nums2[i])
            print(nums1)
        else:
            for i in range(n):
                nums1[i + m] = nums2[i]
        temp = 0
        for i in range(len(nums1)):
            for j in range(i, len(nums1)):
                if nums1[j] < nums1[i]:
                    temp = nums1[i]
                    nums1[i] = nums1[j]
                    nums1[j] = temp
        print(nums1)
            

if __name__ == "__main__":
    a = Solution()
    a.merge([4,5,6,0,0,0], 3, [1,2,3], 3)