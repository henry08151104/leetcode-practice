class Solution:
    def decodeString(self, s: str) -> str:
        cur_num = ''
        cur_char = ''
        stack = []

        for char in s:
            if char != "[" and char != "]" and char.isnumeric() == False:
                cur_char += char
            elif char != "[" and char != "]" and char.isnumeric() == True:
                cur_num += char
            elif char == "[":
                stack.append((cur_char, int(cur_num)))
                cur_char = ''
                cur_num = ''
            elif char == "]":
                prev_str, repeat_time = stack.pop()
                cur_char = prev_str + cur_char * repeat_time

        return cur_char

if __name__ == "__main__":
    ans = Solution()
    result = ans.decodeString('3[a2[c]]')
    print(result)