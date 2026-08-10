class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, num in enumerate(nums):
            aux = target - num
            if aux in seen:
                return [seen[aux], index]
            seen[num] = index
            