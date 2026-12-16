# DAY 001 — Scientific Thinking, Evidence and the Research Notebook

**Track:** Foundations  
**Status:** Starter lesson — complete the tasks and submit evidence for review.  
**Prerequisites:** None.

## 1. Why this matters
MADIVERSE spans many scientific and engineering fields. Before writing code or proposing a medical technology, we need a reliable way to distinguish facts, assumptions, hypotheses and evidence.

## 2. Five important terms
- **Observation:** something recorded using a defined method.
- **Question:** a focused uncertainty we want to investigate.
- **Hypothesis:** a testable proposed explanation or prediction.
- **Experiment:** a planned method for collecting evidence.
- **Conclusion:** what the evidence supports, including uncertainty and limitations.

A hypothesis is not a fact. One successful example does not prove a general rule.

## 3. The research cycle
1. Observe a phenomenon.
2. Ask a specific question.
3. Review existing evidence.
4. Form a testable hypothesis.
5. Define variables and a fair method.
6. Collect and analyze data.
7. Check alternative explanations and errors.
8. Report results, limitations and next questions.

## 4. Example
Question: Does the average of a set of numbers change if we add the same constant to every value?

Hypothesis: If a constant (c) is added to each of (n) values, the mean increases by (c).

For values (x_1,\ldots,x_n), the mean is:
\[
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i
\]
After adding (c):
\[
\frac{1}{n}\sum_{i=1}^{n}(x_i+c)=\bar{x}+c
\]

This is a mathematical demonstration, not a clinical claim.

## 5. Practical
Create a Python script that:
- accepts a list of at least five numbers;
- calculates count, sum, mean, minimum and maximum;
- adds a chosen constant to every value;
- checks that the new mean equals the old mean plus that constant;
- prints a clear result.

Use only synthetic example numbers. Add at least three test cases, including negative and decimal values.

## 6. Research notebook entry
Record:
- Date and question
- Hypothesis
- Method and software version
- Input data (synthetic)
- Expected result
- Actual result
- Test evidence
- Limitations
- What you learned
- Next question

## 7. Assignment
1. Explain observation, hypothesis, experiment and conclusion in your own words.
2. Write the Python practical and tests.
3. Explain why correlation does not automatically establish causation.
4. Give one example of an assumption that could bias a healthcare AI experiment.
5. Identify one safety or privacy risk in health research and a mitigation.

## 8. Completion evidence
Submit the source code, terminal output, test results and completed notebook entry. Do not claim the script passed until you have run it locally.

## 9. Preview
Next lesson: measurement, units, significant figures and dimensional analysis.
