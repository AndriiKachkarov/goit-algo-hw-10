import pandas as pd
from integration import monte_carlo_integration, analytical_integration, f, plot_integration, benchmark_method
from optimization import solve_production_optimization

def main():
    print("--- Production Optimization ---")
    prod_results = solve_production_optimization()
    print(f"Lemonade: {prod_results['lemonade']}")
    print(f"Fruit Juice: {prod_results['fruit_juice']}")

    print("\n")

    print("--- Comparative Integration Analysis (Best of 100 runs) ---")
    a, b = 0, 2
    n_runs = 100

    quad_res, quad_time = benchmark_method(analytical_integration, n_runs, f, a, b)
    target_val = quad_res[0]

    experiments = [1000, 10000, 100000, 1000000]
    results = []

    results.append({
        "Method": "SciPy quad",
        "Points": "N/A",
        "Result": round(target_val, 8),
        "Best_Time_Sec": f"{quad_time:.8f}",
        "Error": 0.0
    })

    for n in experiments:
        mc_val, mc_time = benchmark_method(monte_carlo_integration, n_runs, f, a, b, n)
        error = abs(mc_val - target_val)

        results.append({
            "Method": "Monte Carlo",
            "Points": n,
            "Result": round(mc_val, 6),
            "Best_Time_Sec": f"{mc_time:.8f}",
            "Error": round(error, 6)
        })

    df = pd.DataFrame(results)
    print(df.to_string(index=False))

    plot_integration(a, b)

if __name__ == "__main__":
    main()