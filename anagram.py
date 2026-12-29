class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        smallest=prices[0]
        for i in prices:
            if i<smallest:
                smallest=i
        return smallest
        
c1=Solution()
print(c1.maxProfit([5,6,3,1,7]))