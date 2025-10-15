class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        nums_length = len(nums)
        res = []
        for i_num, v_num in enumerate(nums):
            p_res = 1
            for i in range(0,nums_length):
                if i_num != i:
                    p_res *= nums[i]
            res.append(p_res)
        return res
