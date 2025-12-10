# Algorithms Homework 09

## Algorithm Complexity

| Algorithm           | Time Complexity  | Space Complexity |
|---------------------|------------------|------------------|
| Greedy              | O(n)             | O(n)             |
| Dynamic Programming | O(amount × n)    | O(amount)        |

Where `n` is the number of coin denominations.

## Performance Results

| Amount  | Greedy (1000 iter) | Dynamic (1000 iter) | Ratio      |
|---------|-------------------|---------------------|------------|
| 113     | 0.0002 sec        | 0.02 sec            | ~99x       |
| 1113    | 0.0002 sec        | 0.25 sec            | ~1125x     |
| 5321    | 0.0002 sec        | 1.22 sec            | ~6097x     |
| 14231   | 0.0002 sec        | 3.30 sec            | ~14884x    |
| 512113  | 0.0002 sec        | 137.51 sec          | ~608906x   |

## Conclusions

### Time Efficiency
- **Greedy algorithm** has constant time O(n) - it only iterates through coin denominations once, regardless of the amount
- **Dynamic programming** time grows linearly with amount O(amount × n) - it must compute optimal solution for every value from 1 to amount
- For large amounts (512113), dynamic programming is ~608906x slower than greedy

### Solution Quality
- For the coin set [50, 25, 10, 5, 2, 1], both algorithms produce identical results
- This coin system is "canonical" - greedy always finds the optimal solution
- Example for amount 113: both return {50: 2, 10: 1, 2: 1, 1: 1} = 5 coins

### When to Use Each Algorithm

**Greedy Algorithm:**
- Best for canonical coin systems (most real-world currencies)
- Ideal when performance is critical
- Works well for any amount size
- Simple implementation with O(n) complexity

**Dynamic Programming:**
- Guarantees optimal solution for any coin system
- Required for non-canonical systems (e.g., coins [1, 3, 4] for amount 6: greedy gives 4+1+1=3 coins, DP gives 3+3=2 coins)
- Higher memory O(amount) and time O(amount × n) requirements
- Better suited for smaller amounts

### Recommendation
For cash register systems with standard coin denominations [50, 25, 10, 5, 2, 1], the **Greedy algorithm** is the better choice due to much faster execution and identical results.