class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        result = ""
        while columnNumber > 0:
            digit = (columnNumber - 1) % 26
            result += chr(ord("A") + digit)
            columnNumber = (columnNumber - 1) // 26
        
        return result[::-1]

        
if __name__ == "__main__":
    a = Solution()
    result = a.convertToTitle(701)
    print(result)