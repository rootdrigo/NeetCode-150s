class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d_num_count = {}
        for num in nums:
            d_num_count[num] = d_num_count.setdefault(num, 0) + 1
        res = sorted(list(d_num_count.keys()), key=lambda key:d_num_count[key], reverse=True)
        return res[0:k]
