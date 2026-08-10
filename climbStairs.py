class Solution:
    def climbStairs(self, n: int) -> int:
        last_num = 0
        cur = 1
        i = 0

        while i < n:
            next_num = cur + last_num

            last_num = cur
            cur = next_num

            i += 1

        return cur