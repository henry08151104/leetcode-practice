from collections import deque

class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        R_position = deque()
        D_position = deque()
        for i in range(len(senate)):
            if senate[i] == "R":
                R_position.append(i)
            else:
                D_position.append(i)

        while len(R_position) != 0 and len(D_position) != 0:
            if R_position[0] < D_position[0]:
                R_position.append(R_position[0] + len(senate))
                R_position.popleft()
                D_position.popleft()
            else:
                D_position.append(D_position[0] + len(senate))
                D_position.popleft()
                R_position.popleft()

        if len(R_position) > 0:
            return "Radiant"
        else:
            return "Dire"

if __name__ == "__main__":
    a = Solution()
    result = a.predictPartyVictory("DRRDR")
    print(result)