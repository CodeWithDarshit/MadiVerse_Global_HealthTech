# DAY 006 — Nonlinear Functions, Curves and Real-World Data Patterns

**Track:** Scientific and Mathematical Foundations  
**Status:** In progress — practical and evidence are pending.  
**Prerequisite:** DAY 005 — graphs, coordinates, slope and rate of change.

## 1. Why this matters

Many real systems do not change at a constant rate. Population growth, cooling, learning curves, disease-spread models and sensor responses can be nonlinear. Recognizing the shape of data helps us choose a suitable mathematical model instead of forcing every situation into a straight line.

This lesson uses synthetic data and mathematical examples only. It does not provide clinical predictions.

## 2. Linear versus nonlinear

A linear function has the form:

    y = mx + c

Its slope is constant. Equal changes in x produce equal changes in y.

A nonlinear function does not have one constant slope across its domain. Its graph may curve, rise faster, flatten, or have different regions.

Examples:
- Quadratic: y = x²
- Exponential: y = 2ˣ
- Inverse: y = 10/x, where x ≠ 0
- Logistic-shaped curve: y = 1 / (1 + e⁻ˣ)

## 3. Three core curve families

### A. Quadratic function

    y = x²

| x | y = x² |
|---:|---:|
| -2 | 4 |
| -1 | 1 |
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |

The graph is a U-shaped curve called a **parabola**. It is symmetric around the vertical axis. Its rate of change is not constant.

### B. Exponential function

    y = 2ˣ

| x | y = 2ˣ |
|---:|---:|
| 0 | 1 |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |

When x increases by one, the output is multiplied by two. This is multiplicative growth, not constant additive growth.

### C. Inverse function

    y = 10/x, where x ≠ 0

As x increases on the positive side, y decreases. The function is undefined at x = 0, so a graph must not draw a line through that point.

## 4. Rate of change on a curve

For two points, average rate of change is:

    Average rate = (f(b) - f(a)) / (b - a)

For f(x) = x²:
- From x = 1 to x = 2: (4 − 1) / (2 − 1) = 3
- From x = 2 to x = 3: (9 − 4) / (3 − 2) = 5

The average rate changes from 3 to 5. Therefore, the quadratic curve does not have a constant slope.

The **derivative** is the advanced tool for describing instantaneous rate of change. For now, understand it as the slope at one exact point on a smooth curve. We will study its foundations in a later calculus lesson.

## 5. How scientists use curves

- Biology: growth patterns in a controlled model.
- Pharmacology education: illustrative concentration-versus-time curves.
- Neuroscience: simplified signal-response curves.
- AI engineering: training-loss curves and learning-rate behaviour.
- Hospital operations: queue growth and resource-demand patterns.

A curve fitting real data does not automatically prove a causal explanation. Check data quality, assumptions, uncertainty, alternative models and external validation.

## 6. Practical

Create and run practical.py in this folder. It must:
1. Generate x values from -5 to 5 in steps of 0.5.
2. Calculate x², 2ˣ, and 10/x (leave inverse blank at x = 0).
3. Save the generated table as outputs/curve_data.csv.
4. Plot the three functions as separate labelled curves and save outputs/nonlinear_curves.png.
5. Run the included assertions.
6. Calculate two average rates of change for x²: from 1 to 2, and from 2 to 3.

Install Matplotlib in your active Python environment:

    python -m pip install matplotlib

Run:

    python practical.py

## 7. Research notebook

Record the following in research-notes.md:
- Date and question
- Which functions were compared
- Predicted shape of each graph
- What the graph actually showed
- The two calculated average rates of change
- Any error or unexpected result
- Limitations of these simple mathematical models
- One new question for further investigation

## 8. Assignments

See assignment.md. Use your own words and show calculations. Do not submit only screenshots without source code.

## 9. Safety and scientific integrity

The functions in this lesson are teaching examples, not validated biological, medical or operational models. Do not use them to make patient-care, diagnosis, dosing or treatment decisions. Real-world modelling requires domain expertise, suitable data, validation, uncertainty analysis, governance and relevant approvals.

## 10. Completion evidence

Submit:
- practical.py
- Terminal output showing assertions passed
- outputs/curve_data.csv
- outputs/nonlinear_curves.png
- Completed research-notes.md
- Answers to assignment.md

A lesson is not complete just because files exist.

**Next lesson preview:** DAY 007 — Exponents, Logarithms and Orders of Magnitude.
