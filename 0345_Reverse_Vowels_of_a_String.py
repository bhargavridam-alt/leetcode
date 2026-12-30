class Solution:
    def reverseVowels(self, s: str) -> str:
        x = set("aeiouAEIOU")
        a = list(s)
        i = 0
        j = len(s)-1
        while i<j:
            if (a[i] in x) and (a[j] in x):
                a[i],a[j] = a[j],a[i]
                i+=1
                j-=1 
            elif a[i] not in x:
                i+=1
            elif a[j] not in x:
                j-=1
        return "".join(a)
            