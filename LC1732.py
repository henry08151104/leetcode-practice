class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        ans_list = [0]
        for i in range(len(gain)):
            ans_list.append(ans_list[i] + gain[i])
        return max(ans_list)

if __name__ == "__main__":
    a = Solution()
    result = a.largestAltitude([-5,1,5,0,-7])
    print(result)