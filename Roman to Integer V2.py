roman = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}

class Solution(object):
    def romanToInt(self, s):
        total = 0

        s = s.replace("IV", "IIII")
        s = s.replace("IX", "VIIII")
        s = s.replace("XL", "XXXX")
        s = s.replace("XC", "LXXXX")
        s = s.replace("CD", "CCCC")
        s = s.replace("CM", "DCCCC")

        for i in s:
            total += roman[i]
        return total

if __name__ == "__main__":
    ans = Solution()
    result = ans.romanToInt("MCMXCIV")
    print(result)