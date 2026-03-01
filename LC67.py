class Solution(object):
    def addBinary(self, a: str, b: str):
        ans = ""
        carry = 0
        a = a[::-1]
        b = b[::-1]
        for i in range(max(len(a), len(b))):
            digitA = int(a[i]) if i < len(a) else 0
            digitB = int(b[i]) if i < len(b) else 0

            total = digitA + digitB + carry
            char = total % 2
            ans = ans + str(char)
            carry = total // 2
        
        if carry != 0:
            ans += "1"
        
        ans = ans[::-1]
        return ans

if __name__ == "__main__":
    a = Solution()
    result = a.addBinary("11", "1")
    print(result)