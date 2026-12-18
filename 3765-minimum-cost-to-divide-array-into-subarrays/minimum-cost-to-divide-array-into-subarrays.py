class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        N = [0, *accumulate(nums)]  
        S = [*accumulate(cost[::-1])][::-1]  

        hull, head, dp = [], 0, 0 
        for i in range(n):
            m, b, at = S[i], dp + (k - N[i]) * S[i], 0  
            while hull and (at := -((hull[-1][2] - b) // (hull[-1][1] - m))) <= hull[-1][0]:
                hull.pop()  
            hull.append((at, m, b))

            x = N[i + 1]
            while head + 1 < len(hull) and hull[head + 1][0] <= x:
                head += 1  
            _, m, b = hull[head]
            dp = m * x + b

        return dp