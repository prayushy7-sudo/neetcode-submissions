class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        c=0
        for i in range(len(flowerbed)):
            l = 0 if i == 0 else flowerbed[i-1]
            r = 0 if i == len(flowerbed)-1 else flowerbed[i+1]
            cr=flowerbed[i]
            if l==0 and cr==0 and r==0:
                flowerbed[i]=1
                c+=1
        return c>=n        

        