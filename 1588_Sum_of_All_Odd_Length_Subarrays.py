class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        c = 0
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if len(arr[i:j+1])%2!=0:
                    c+=sum(arr[i:j+1])
        return c+sum(arr)