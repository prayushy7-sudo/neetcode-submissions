class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        f={}
        n=len(nums)
        for i in range(n):
            f[nums[i]]=f.get(nums[i],0)+1
        fs=sorted(f.values())
        for i in range(len(fs)):
            if fs[i]>(n//2):
                return [k for k,v in f.items() if v==fs[i]][0]    
        