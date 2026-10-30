class Solution:
    def reverseWords(self, s: str) -> str:
        reverse_list = []
        temp = []
        for i in range(len(s)):
            if s[i] != " ":
                temp.append(s[i])    
            elif len(temp) != 0:
                reverse_list.append("".join(temp))
                temp = []
        if len(temp) != 0:
            reverse_list.append("".join(temp))
        reverse_list = reverse_list[::-1]
        return " ".join(reverse_list)

        # 內建涵式寫法
        # return " ".join(s.split()[::-1])
if __name__ == "__main__":
    ans = Solution()
    result = ans.reverseWords("the sky is blue")
    print(result)