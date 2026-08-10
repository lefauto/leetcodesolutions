class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        leng = 0
        flag = False
        for l in reversed(s):
            if l == ' ' and flag:
                return leng
            elif l == ' ':
                continue
            else:
                leng += 1
                flag = True
        return leng
            