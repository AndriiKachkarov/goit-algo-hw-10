# Comparative Analysis: Monte Carlo vs. SciPy Quad

## 1. Accuracy and Error Convergence

The analytical value of the integral $\int_0^2 x^2 \, dx$ is exactly $8/3 \approx 2.666667$.

- **Precision Gap**: With only 1,000 points, the Monte Carlo method has a significant error ($0.162667$), which is
  roughly 6% deviation from the true value.
- **Law of Large Numbers**: As predicted, the error decreases as the number of points increases. At 1,000,000 points,
  the error drops to $0.000173$.
- **Efficiency of Convergence**: To reduce the error by a factor of ~100 (from $0.014$ to $0.00017$), we had to increase
  the number of points 10 times (from $10^5$ to $10^6$). This confirms the stochastic nature of the method where
  precision gains require exponentially more computation.

## 2. Performance and Computational Cost

The execution time was measured using the "Best-of-100" approach to eliminate OS background interference.

- **The "Speed King"**: The `SciPy quad` function is the absolute winner, completing the task in 0.00000890 seconds.
- **Relative Slowdown**:
    - Monte Carlo ($10^3$ points) is 5.2x slower than quad.
    - Monte Carlo ($10^6$ points) is 3,440x slower than quad.
- **Scalability**: The time for Monte Carlo grows linearly with the number of points ($O(N)$). For example, $10^6$
  points takes roughly 10 times longer than $10^5$ points ($0.030s$ vs $0.003s$).

## 3. Comparative Table

| Methric        | SciPy quad    | Monte Carlo (1M points) | Difference / Factor  |
|----------------|---------------|-------------------------|----------------------|
| Execution Time | 0.00000890 s  | 0.03061730 s            | MC is ~3,440x slower |
| Absolute Error | 0.000000      | 0.000173                | MC is less precise   |
| Stability      | Deterministic | Stochastic (Random)     | -                    |

## Final Conclusions

1. **Superiority of Specialized Algorithms**: For simple one-dimensional continuous functions, the SciPy quad function (
   based on adaptive quadrature) is incomparably more efficient than the Monte Carlo method in both speed and precision.
2. **The Cost of Randomness**: The Monte Carlo method is a "brute-force" approach. While it is statistically guaranteed
   to converge to the correct answer, the computational cost to achieve high precision ($<0.0001$) is very high compared
   to analytical-numerical methods.
3. **Methodological Value**: Although Monte Carlo is slower for this specific case, the benchmark shows it is still
   viable for practical use when $N=10^6$, as the total time ($30ms$) remains well within acceptable limits for most
   simulation tasks.
