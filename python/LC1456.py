class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        Vowel_list = ['a', 'e', 'i', 'o', 'u']
        window_letter = s[:k]
        max_count = 0
        for i in window_letter:
            if i in Vowel_list:
                max_count += 1
        count = max_count
        for i in range(k, len(s)):
            if s[i-k] in Vowel_list:
                count -= 1
            if s[i] in Vowel_list:
                count += 1
            max_count = max(max_count, count)
        return max_count


if __name__ == "__main__":
    a = Solution()
    result = a.maxVowels("abciiidef", 3)
    print(result)