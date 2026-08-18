# Logarithmic Digit Sum Analysis

A Python script that analyzes and visualizes how the sum of individual digits scales as a function of $\log_{10}(x)$ across massive ranges (up to $10^{20}$).

---

### What Is Happening?

* **Fractal Sawtooth Pattern:** As $x$ increases, its digit sum $y$ grows sequentially within each order of magnitude (e.g., $100 \to 199$), then sharply resets at boundary transitions (e.g., $999 \to 1000$).
* **Theoretical Envelope ($9 \log_{10}(x)$):** The absolute maximum digit sum for any $x$ consists entirely of nines ($9, 99, 999$). Plotted against $\log_{10}(x)$, these peak bounds form a perfectly straight linear ceiling.
* **Rolling Trendline:** By calculating a rolling average over a moving window, the script smooths out the local oscillations to show the long-term expected digit sum, which grows linearly at roughly $4.5 \log_{10}(x)$.

---

### Key Technical Features

* **High-Power Integer Sampling:** Uses `math.log10` and `sys.set_int_max_str_digits` to prevent memory crashes and bypass Python's integer-to-string limits when working above $10^{4300}$.
* **Logarithmic Sampling:** Samples exponential points instead of continuous sequential arrays to run instantly without exhausting RAM.