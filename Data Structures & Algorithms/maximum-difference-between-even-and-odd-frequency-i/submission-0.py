from collections import Counter

class Solution:
    def maxDifference(self, s: str) -> int:
        f=Counter(s)
        mx=0
        mn=float('inf')
        for c in f.values():
            if c%2==1:
                mx=max(mx,c)
            else:
                mn=min(mn,c)
        return mx-mn