class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        n = min(len(str1), len(str2))
        for i in range(n, 0, -1):
            temp_str = str1[:i]
            if (len(str1) % i == 0) and (len(str2) % i == 0):
                if (str1 == temp_str * (len(str1) // i)) and (str2 == temp_str * (len(str2) // i)):
                    return temp_str
        return ""
            
if __name__ == "__main__":
    a = Solution()
    result = a.gcdOfStrings("ABCABC", "ABC")
    print(result)