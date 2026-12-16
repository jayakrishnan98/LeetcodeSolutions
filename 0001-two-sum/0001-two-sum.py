class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hash = {}

        for idx, num in enumerate(nums):
            complement = target - num
            if complement in hash:
                return [hash[complement], idx]

            hash[num] = idx
        
        return [-1, -1]