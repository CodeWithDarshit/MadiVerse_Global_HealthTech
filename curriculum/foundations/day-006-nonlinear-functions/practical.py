"""DAY 006: Explore three nonlinear functions with synthetic data."""

import csv
import math
from pathlib import Path

import matplotlib.pyplot as plt


def quadratic(x):
    return x ** 2


def exponential(x):
    return 2 ** x


def inverse(x):
    if x == 0:
        return None
    return 10 / x


def average_rate(function, start, end):
    if end == start:
        raise ValueError("start and end must be different")
    return (function(end) - function(start)) / (end - start)


def main():
    lesson_dir = Path(__file__).resolve().parent
    output_dir = lesson_dir / "outputs"
    output_dir.mkdir(exist_ok=True)

    x_values = [step / 2 for step in range(-10, 11)]
    rows = []

    for x in x_values:
        rows.append({
            "x": x,
            "quadratic_x_squared": quadratic(x),
            "exponential_2_to_x": exponential(x),
            "inverse_10_over_x": inverse(x),
        })

    csv_path = output_dir / "curve_data.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    # Verification checks.
    assert quadratic(-2) == quadratic(2)
    assert math.isclose(exponential(3), 2 * exponential(2))
    assert math.isclose(inverse(2) * 2, 10)
    assert inverse(0) is None

    rate_1_to_2 = average_rate(quadratic, 1, 2)
    rate_2_to_3 = average_rate(quadratic, 2, 3)
    assert math.isclose(rate_1_to_2, 3)
    assert math.isclose(rate_2_to_3, 5)

    # Do not connect the inverse curve through x = 0.
    inverse_x = [x for x in x_values if x != 0]
    inverse_y = [inverse(x) for x in inverse_x]

    plt.figure(figsize=(10, 6))
    plt.plot(x_values, [quadratic(x) for x in x_values], label="Quadratic: y = x^2")
    plt.plot(x_values, [exponential(x) for x in x_values], label="Exponential: y = 2^x")
    plt.plot(inverse_x, inverse_y, label="Inverse: y = 10/x")
    plt.axvline(0, linewidth=0.8)
    plt.axhline(0, linewidth=0.8)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("DAY 006 — Three Nonlinear Functions")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    image_path = output_dir / "nonlinear_curves.png"
    plt.savefig(image_path, dpi=160)
    plt.close()

    print("DAY 006 checks: PASSED")
    print(f"Average rate of x^2 from 1 to 2: {rate_1_to_2}")
    print(f"Average rate of x^2 from 2 to 3: {rate_2_to_3}")
    print(f"CSV saved to: {csv_path}")
    print(f"Graph saved to: {image_path}")


if __name__ == "__main__":
    main()
