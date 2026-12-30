class Solution(object):
    def threeConsecutiveOdds(self, arr):
        for i in range(1,len(arr)-1):
            prev=arr[i-1]
            curr=arr[i]
            nex=arr[i+1]
            if prev%2!=0 and curr%2!=0 and nex%2!=0:
                return True
        return False