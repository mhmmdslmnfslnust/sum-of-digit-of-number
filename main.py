import math
import sys
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Remove string conversion limits for large integers
sys.set_int_max_str_digits(100000)


def digit_sum(n) -> int:
    clean_int = int(n)
    return sum(int(d) for d in str(abs(clean_int)))


def analyze_digit_sum_trend(max_power=20, num_samples=100000, window_size=1000):
    # Logarithmic sampling across orders of magnitude
    exponent_samples = np.linspace(0, max_power, num_samples)

    # Convert sampled powers to Python ints
    x_values = [int(10**exp) for exp in exponent_samples]
    # Keep unique values while maintaining order
    x_values = list(dict.fromkeys(x_values))

    # Compute digit sums
    y_values = np.array([digit_sum(x) for x in x_values])

    # Fix: Use math.log10() instead of np.log10() for Python int objects
    log_x = np.array([math.log10(x) if x > 0 else 0.0 for x in x_values])

    # Rolling average
    df = pd.DataFrame({"log_x": log_x, "y": y_values})
    df["rolling_avg"] = df["y"].rolling(window=window_size, center=True).mean()

    # Theoretical envelope
    theoretical_max = 9 * log_x

    # Plotting
    plt.figure(figsize=(12, 6))
    plt.plot(
        log_x,
        y_values,
        ",",
        color="skyblue",
        alpha=0.3,
        label="Raw Digit Sum Sampled",
    )
    plt.plot(
        df["log_x"],
        df["rolling_avg"],
        color="red",
        linewidth=2,
        label=f"Rolling Average (Window={window_size})",
    )
    plt.plot(
        log_x,
        theoretical_max,
        "--",
        color="black",
        linewidth=1.5,
        label=r"Theoretical Envelope $9 \log_{10}(x)$",
    )

    plt.title(f"Digit Sum Trend up to $10^{{{max_power}}}$")
    plt.xlabel(r"$\log_{10}(x)$")
    plt.ylabel("Sum of Digits ($y$)")
    plt.legend(loc="upper left")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    analyze_digit_sum_trend(max_power=20, num_samples=100000, window_size=1000)