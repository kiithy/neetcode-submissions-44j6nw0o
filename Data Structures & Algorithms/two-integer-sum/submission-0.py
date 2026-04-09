class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dd = {}
        for idx, val in enumerate(nums):
            print(idx, val)
            remainder = target - val
            if remainder in dd.keys():
                return [dd[remainder], idx]
            else: 
                dd[val] = idx
            if idx == len(nums) - 1:
                return []