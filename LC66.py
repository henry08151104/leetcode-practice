class Solution:
    def plusOne(self, digits):
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            elif digits[i] == 9:
                digits[i] = 0
        
        digits.insert(0, 1)
        return digits
            

if __name__ == "__main__":
    a = Solution()
    result = a.plusOne([1, 9, 9])
    print(result)