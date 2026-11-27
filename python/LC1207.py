class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        num_dict = {}
        for num in arr:
            if num not in num_dict:
                num_dict[num] = 1
            else:
                num_dict[num] += 1
        key_set = set(num_dict.keys())
        value_set = set(num_dict.values())
        return len(key_set) == len(value_set)

if __name__ == "__main__":
    a = Solution()
    result = a.uniqueOccurrences([-3,0,1,-3,1,1,1,-3,10,0])
    print(result)