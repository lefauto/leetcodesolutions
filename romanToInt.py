class Solution:
    def romanToInt(self, s: str) -> int:
        dict = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        integer = 0
        for index, alg in enumerate(s):
            next = index + 1
            if next < len(s) and dict[s[next]] > dict[alg]:
                integer -=dict[alg]
            else:
                integer +=dict[alg]
        return integer