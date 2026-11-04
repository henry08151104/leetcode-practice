class Solution:
    def compress(self, chars: list[str]) -> int:
        read = 0
        write = 0
        while read < len(chars):
            temp = chars[read]
            count = 0
            while read < len(chars) and chars[read] == temp:
                read += 1
                count += 1
            chars[write] = temp
            write += 1
            if count > 1:
                for i in str(count):
                    chars[write] = i
                    write += 1
        return write

if __name__ == "__main__":
    ans = Solution()
    result = ans.compress(["a","a","b","b","c","c","c"])
    print(result)