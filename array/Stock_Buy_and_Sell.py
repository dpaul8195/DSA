prices = [7, 1, 5, 3, 6, 4]
buy = 0
sell = 0

profit = 0
for i in range(len(prices)):
    if(prices[i] < prices[buy]):
        profit = max(profit, prices[sell] - prices[buy])
        buy = i
        sell = i
    if(prices[i] > prices[sell]):
        sell = i
        profit = max(profit, prices[sell] - prices[buy])


print(profit)
