import timeit
from typing import Dict, List


class CoinChanger:
    def __init__(self, coins: List[int] = None):
        self.coins = sorted(coins or [50, 25, 10, 5, 2, 1], reverse=True)

    def find_coins_greedy(self, amount: int) -> Dict[int, int]:
        result = {}
        for coin in self.coins:
            if amount >= coin:
                result[coin] = amount // coin
                amount %= coin
        return result

    def find_min_coins(self, amount: int) -> Dict[int, int]:
        min_coins = [float('inf')] * (amount + 1)
        min_coins[0] = 0
        last_coin = [0] * (amount + 1)

        for i in range(1, amount + 1):
            for coin in self.coins:
                prev = i - coin
                if prev >= 0 and min_coins[prev] + 1 < min_coins[i]:
                    min_coins[i] = min_coins[prev] + 1
                    last_coin[i] = coin

        result = {}
        while amount > 0:
            coin = last_coin[amount]
            result[coin] = result.get(coin, 0) + 1
            amount -= coin
        return result

    def compare_algorithms(self, test_amounts: List[int] = None, iterations: int = 1000):
        test_amounts = test_amounts or [113, 1113, 5321, 14231, 512113]

        print("\nCoin Change Algorithm Comparison")
        print("Coins:", self.coins, "\n")

        for amount in test_amounts:
            greedy_result = self.find_coins_greedy(amount)
            dynamic_result = self.find_min_coins(amount)

            greedy_time = timeit.timeit(lambda a=amount: self.find_coins_greedy(a), number=iterations)
            dynamic_time = timeit.timeit(lambda a=amount: self.find_min_coins(a), number=iterations)

            print(f"Amount: {amount}")
            print(f"  Greedy:  {greedy_result} | coins: {sum(greedy_result.values())} | {greedy_time:.6f}s")
            print(f"  Dynamic: {dynamic_result} | coins: {sum(dynamic_result.values())} | {dynamic_time:.6f}s")
            print(f"  Ratio: {dynamic_time / greedy_time:.2f}x\n")


if __name__ == "__main__":
    changer = CoinChanger()

    print("Demo for 113:")
    print("Greedy:", changer.find_coins_greedy(113))
    print("Dynamic:", changer.find_min_coins(113))

    changer.compare_algorithms()