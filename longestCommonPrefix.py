class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        shortest_len = 201
        shortest_str = ""
        longest_prefix = ""

        for string in strs:
            if len(string) < shortest_len:
                shortest_len = len(string)
                shortest_str = string
        
        for index, x in enumerate(shortest_str):
            for string in strs:
                if x != string[index]:
                    return longest_prefix
            longest_prefix = longest_prefix + x
        return longest_prefix
''' 1. Identificar menor string da lista
    2. Verificar o primeiro caractere de todas strings, para então ver o segundo

    Notas:
    - For Index -> For Str: Todos primeiros caracteres
    - For Str -> For Index: Toda primeira str
'''  