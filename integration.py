import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt
import time

def f(x: float) -> float:
    """
    Function to integrate: f(x) = x^2
    :param x: input value
    :return: f(x)
    """
    return x ** 2

def monte_carlo_integration(func: callable, a: float, b: float, num_points: int) -> float:
    """
    Estimates the definite integral of a function using the Monte Carlo method.
    :param func: The function to integrate.
    :param a: Integration lower limit
    :param b: Integration upper limit
    :param num_points: Number of random points to sample
    :return: Estimated integral value
    """
    x_rand = np.random.uniform(a, b, num_points)
    y_max = func(b) if func(b) > func(a) else func(a)
    y_rand = np.random.uniform(0, y_max, num_points)

    under_curve = np.sum(y_rand < func(x_rand))

    area_rectangle = (b - a) * y_max
    mc_result = area_rectangle * (under_curve / num_points)

    return mc_result

def analytical_integration(func: callable, a: float, b: float) -> tuple[float, float]:
    """
    Computes the definite integral of a function using SciPy's quad method.
    :param func: The function to integrate.
    :param a: Integration lower limit
    :param b: Integration upper limit
    :return: A tuple containing the integral result and the estimated error.
    """
    result, error = spi.quad(func, a, b)
    return result, error


def plot_integration(a: float, b: float) -> None:
    """
    Plots the function f(x) = x^2 and shades the area under the curve from a to b.
    :param a: integration lower limit
    :param b: integration upper limit
    """
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    fig, ax = plt.subplots()

    ax.plot(x, y, 'r', linewidth=2)

    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')

    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
    plt.grid()
    plt.show()

def benchmark_method(method_func: callable, n_runs: int, *args) -> tuple[any, float]:
    """
    Runs a method multiple times and returns the best execution time
    along with the result of the last successful run.
    """
    best_time = float('inf')
    result = None

    for _ in range(n_runs):
        start = time.perf_counter()
        result = method_func(*args)
        end = time.perf_counter()

        duration = end - start
        if duration < best_time:
            best_time = duration

    return result, best_time