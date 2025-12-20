from optimization import solve_production_optimization

def main():
    print("--- Production Optimization ---")
    prod_results = solve_production_optimization()
    print(f"Lemonade: {prod_results['lemonade']}")
    print(f"Fruit Juice: {prod_results['fruit_juice']}")

    print("\n")

if __name__ == "__main__":
    main()