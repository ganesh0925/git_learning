def maxProfit(prices, fee):
    hold = -prices[0]      # Maximum profit while holding a stock
    buy_parity = prices[0] % 2

    cash = 0               # Maximum profit without holding

    for i in range(1, len(prices)):
        price = prices[i]

        # Try selling only if parity differs
        if price % 2 != buy_parity:
            if hold + price - fee > cash:
                cash = hold + price - fee

        # Buy today if beneficial
        if cash - price > hold:
            hold = cash - price
            buy_parity = price % 2

    return cash


n = int(input())
fee = int(input())
prices = list(map(int, input().split()))

print(maxProfit(prices, fee))