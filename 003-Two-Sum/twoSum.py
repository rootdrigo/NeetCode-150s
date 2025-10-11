class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        for (i_index, i_value) in enumerate(nums):
            for j_index in range(i_index+1, len(nums)):
                if (i_value + nums[j_index]) == target:
                    res = [i_index, j_index]
        return res
