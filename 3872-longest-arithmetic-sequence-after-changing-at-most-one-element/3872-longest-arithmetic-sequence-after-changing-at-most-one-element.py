class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2 :
            return n
        

        left = [defaultdict(int) for _ in range(n)]
        best_left =[1]*n

        ans = 2 

        for i in range(1 , n):
            d = nums[i] - nums[i-1]

            prev_len = left[i-1].get(d , 1)
            curr_len = prev_len + 1

            left[i][d] = curr_len

            best_left[i] = curr_len

            if curr_len > ans :
                ans = curr_len
            

        
        right = [defaultdict(int) for _ in range(n)]
        best_right = [1]*n

        for i in range(n-2 , -1 , -1):
            d = nums[i+1] - nums[i]
            next_len = right[i+1].get(d ,1)
            curr_len = next_len + 1

            right[i][d] = curr_len
            best_right[i] = curr_len
            if curr_len > ans:
                ans = curr_len
        

        for i in range(n):
            if i == 0:
                ans = max(ans , best_right[1] + 1)
                continue
            
            if i == n-1:
                ans = max(ans , best_left[n-2] + 1)
                continue
            
            ans = max(ans , best_left[i-1] + 1)

            ans = max(ans , best_right[i+ 1] + 1)

            diff_span = nums[i+1] - nums[i-1]

            if diff_span %2 == 0:
                d = diff_span // 2
                left_len = left[i-1].get(d,1)
                right_len = right[i+1].get(d,1)
                ans = max(ans , left_len + right_len + 1)
        
        return ans