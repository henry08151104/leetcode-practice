class Solution:
    def count_letter(self, word):
        word_dict = {}
        for letter in word:
            if letter in word_dict:
                word_dict[letter] += 1
            else:
                word_dict[letter] = 1
        return word_dict
    
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False
        
        word1_dict = self.count_letter(word1)
        word2_dict = self.count_letter(word2)

        list1 = sorted(word1_dict.values())
        list2 = sorted(word2_dict.values())

        return (word1_dict.keys() == word2_dict.keys()) and (list1 == list2)
        
if __name__ == "__main__":
    a = Solution()
    result = a.closeStrings("aaabbbbccddeeeeefffff", "aaaaabbcccdddeeeeffff")
    print(result)