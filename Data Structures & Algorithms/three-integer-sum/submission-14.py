class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Sort first
        nums = sorted(nums)

        # Outer Loop
        idx = 0
        output = []
        previous = 0
        for i in range(len(nums)):
            if nums[i] > 0:
                break
            elif i > 0 and nums[i] == nums[i-1]:
                continue
            
            # set up left and right pointers

            l = i + 1
            r = len(nums) - 1
            while l < r:
                summ = nums[i] + nums[l] + nums[r]
                
                # Sum is 0
                if summ == 0:
                    ls = [nums[i], nums[l], nums[r]]
                    l += 1
                    r -= 1
                    output.append(ls)

                    while l<r and nums[l] == nums[l-1]:
                        l += 1
                    while l<r and nums[r] == nums[r+1]:
                        r -= 1
                elif summ < 0:
                    l += 1
                    continue
                else: 
                    r -= 1
                    continue
                    
        return output


