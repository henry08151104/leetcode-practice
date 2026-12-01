class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        row_dict = {}
        col_list = []
        count = 0
        for i in range(len(grid)):
            if tuple(grid[i]) not in row_dict:
                row_dict[tuple(grid[i])] = 1
            else:
                row_dict[tuple(grid[i])] += 1

        for i in range(len(grid)):
            col_list = []
            for j in range(len(grid)):
                col_list.append(grid[j][i])
            if tuple(col_list) in row_dict:
                count += row_dict[tuple(col_list)]

        return count
    
if __name__ == "__main__":
    a = Solution()
    result = a.equalPairs([[3,1,2,2],[1,4,4,5],[2,4,2,2],[2,4,2,2]])
    print(result)