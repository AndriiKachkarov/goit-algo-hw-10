import pulp

def solve_production_optimization():
    """
    Solves the production optimization problem for maximizing the total output of Lemonade and Fruit Juice
    given the resource constraints.
    :return:
    A dictionary with the optimal quantities of Lemonade and Fruit Juice to produce.
    """

    # Model initialization
    model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

    # Variables declaration
    # Using integer variables for the number of units produced, as partial units are not feasible
    lemonade = pulp.LpVariable('Lemonade', lowBound=0, cat='Integer')
    fruit_juice = pulp.LpVariable('Fruit_Juice', lowBound=0, cat='Integer')

    # Objective function: maximize total production
    model += lemonade + fruit_juice, "Total_Production"

    # Resource constraints
    model += 2 * lemonade + 1 * fruit_juice <= 100, "Water_Constraint"
    model += 1 * lemonade <= 50, "Sugar_Constraint"
    model += 1 * lemonade <= 30, "Lemon_Juice_Constraint"
    model += 2 * fruit_juice <= 40, "Fruit_Puree_Constraint"

    # Model solving
    model.solve(pulp.PULP_CBC_CMD(msg=0))

    return {
        "lemonade": lemonade.varValue,
        "fruit_juice": fruit_juice.varValue,
    }