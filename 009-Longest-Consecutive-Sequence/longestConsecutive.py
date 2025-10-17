class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # get non-duplicates
        numSet = set(nums)
        
        longest = 0

        for num in numSet:
            # check if current number is the begining of the chain
            # if the previous number is not present
            if (num -1) not in numSet:
                # you start the chain count
                length = 1
                # check how many +1 steps can you make on the chain
                while (num + length) in numSet:
                    length += 1
                #keep the longest value found
                longest = max(length, longest)
        return longest
