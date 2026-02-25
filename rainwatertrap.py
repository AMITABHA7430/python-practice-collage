class Solution:
    def maxWater(self, arr):
        res = 0
        n = len(arr)
        
        for i in range(n):
            left = arr[i]
            for j in range(i):
                left = max(left, arr[j])
            
            right = arr[i]
            for k in range(i+1, n):
                right = max(right, arr[k])
            
            res += (min(left, right) - arr[i])
            
        return res
