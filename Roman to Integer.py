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
        for i in range(len(s)-1):
            if roman[s[i]] < roman[s[i+1]]:
                total -= roman[s[i]]
            else:
                total += roman[s[i]]

        return total + roman[s[len(s)-1]]

if __name__ == "__main__":
    ans = Solution()
    result = ans.romanToInt("MCMXCIV")
    print(result)