class Solution:
    def maxProfit(self, prices: List[int]) -> int:


        max_prof = 0

        buying_price = prices[0]
        for price in prices:

            if price <= buying_price:
                buying_price = price

            if price - buying_price > max_prof:
                max_prof = price - buying_price

        return max_prof
            



