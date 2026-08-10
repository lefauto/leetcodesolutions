# Since the index of the duplicates number are dummys (doesn't matter for the solution), its possible to overwrite the list using "k" as an index.

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen = []
        k = 1 # quantity of unique natural numbers (at least 1)

        if len(nums) == 1:
            return k

        for i in range(1, len(nums)):
            if nums[i] != nums[k - 1]:
                nums[k] = nums[i]
                k += 1

        return k