class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        num_list = []
        for num in asteroids:
            alive = True

            while len(num_list) != 0 and num_list[-1] > 0 and num < 0:
                if num_list[-1] > abs(num):
                    alive = False
                    break
                elif num_list[-1] == abs(num):
                    num_list.pop()
                    alive = False
                    break
                else:
                    num_list.pop()

            if alive:
                num_list.append(num)

        return num_list

if __name__ == "__main__":
    a = Solution()
    result = a.asteroidCollision([3,5,-6,2,-1,4])
    print(result)