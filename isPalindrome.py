class Solution:
    def isPalindrome(self, x: int) -> bool:
        x = str(x)
        length = len(x)

        for num in range(length // 2): # / division -> // floor division
            if x[num] != x[-(num + 1)]:
                return False
        return True
            