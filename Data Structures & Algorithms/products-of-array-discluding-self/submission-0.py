class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l_multi = 1
        r_multi = 1
        n = len(nums)

        r_rray = [0] * n 
        l_rray = [0] * n 

        for i in range(n):

            j = -i -1
            l_rray[i] = l_multi
            r_rray[j] = r_multi

            l_multi *= nums[i]
            r_multi *= nums[j]            

        return [l*r for l, r in zip(l_rray, r_rray) ]