class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        set=[]
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                set.append(prices[i]-prices[j])
                set.sort()
        return set[0]
