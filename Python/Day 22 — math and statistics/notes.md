# Day 22 — math and statistics

## 1. Introduction

Python provides two useful standard-library modules for numerical calculations and basic statistical analysis:

- `math` — mathematical constants and functions such as square root, powers, logarithms, trigonometry, rounding, and factorials.
- `statistics` — descriptive statistics such as mean, median, mode, variance, and standard deviation.

```python
import math
import statistics
```

Both modules are included with Python. You do not need to install them separately.

This day focuses on understanding common mathematical and statistical operations using Python's built-in capabilities. These modules are useful in data analysis, scientific calculations, simulations, and general programming.

---

## 2. The `math` Module

### 2.1 What is the `math` module?

The `math` module provides mathematical functions and constants for working with real numbers.

```python
import math

print(math.sqrt(25))
print(math.pi)
```

Most functions in this module operate on integers or floating-point numbers and return a numeric result.

Some functions can raise exceptions for invalid inputs. For example, `math.sqrt(-1)` raises `ValueError` because the real square root of a negative number is not defined.

### 2.2 Mathematical constants

The `math` module provides several commonly used constants.

| Constant | Meaning | Example |
|---|---|---|
| `math.pi` | The mathematical constant π | `3.14159...` |
| `math.e` | Euler's number | `2.71828...` |
| `math.tau` | 2 × π | `6.28318...` |
| `math.inf` | Positive infinity | `inf` |
| `math.nan` | Not a Number | `nan` |

Example:

```python
import math

print("Pi:", math.pi)
print("Euler's number:", math.e)
print("Tau:", math.tau)
print("Infinity:", math.inf)
print("Not a number:", math.nan)
```

**Important:** `math.nan` has unusual comparison behavior. A NaN value is not equal to itself:

```python
value = math.nan

print(value == value)  # False
print(math.isnan(value))  # True
```

Use `math.isnan()` to test for NaN values.

### 2.3 `math.sqrt(x)`

Returns the square root of a number.

**Syntax:**

```python
math.sqrt(x)
```

- `x`: non-negative real number.
- **Return value:** `float`.

```python
import math

result = math.sqrt(64)
print(result)  # 8.0
```

A negative argument raises `ValueError`.

### 2.4 `math.pow(x, y)`

Returns `x` raised to the power `y`, as a floating-point value.

**Syntax:**

```python
math.pow(x, y)
```

- `x`: base.
- `y`: exponent.
- **Return value:** `float`.

```python
print(math.pow(2, 3))  # 8.0
```

Python also supports the `**` operator and built-in `pow()` function:

```python
print(2 ** 3)       # 8
print(pow(2, 3))    # 8
```

For ordinary integer arithmetic, `**` or built-in `pow()` is often preferable because they can preserve integer results. `math.pow()` converts its arguments to floating-point values.

The built-in `pow(base, exp, mod)` also supports modular exponentiation:

```python
print(pow(2, 5, 3))  # (2 ** 5) % 3 = 2
```

`math.pow()` does not accept the three-argument modular form.

### 2.5 `math.ceil(x)` and `math.floor(x)`

These functions round a number toward a particular direction.

**`math.ceil(x)`** returns the smallest integer greater than or equal to `x`.

**`math.floor(x)`** returns the largest integer less than or equal to `x`.

```python
import math

print(math.ceil(4.2))    # 5
print(math.floor(4.8))   # 4

print(math.ceil(-4.2))   # -4
print(math.floor(-4.2))  # -5
```

Notice the behavior for negative values. Floor moves toward negative infinity, while ceiling moves toward positive infinity.

Both return integers.

### 2.6 `math.trunc(x)`

Removes the fractional part of a number by truncating toward zero.

```python
print(math.trunc(4.9))    # 4
print(math.trunc(-4.9))   # -4
```

Compare:

| Value | `ceil()` | `floor()` | `trunc()` |
|---:|---:|---:|---:|
| `4.7` | `5` | `4` | `4` |
| `4.0` | `4` | `4` | `4` |
| `-4.7` | `-4` | `-5` | `-4` |

### 2.7 `math.fabs(x)`

Returns the absolute value of a number as a floating-point value.

```python
print(math.fabs(-15))  # 15.0
```

Python also has the built-in `abs()` function:

```python
print(abs(-15))  # 15
```

Use `abs()` for general-purpose absolute value calculations. `math.fabs()` always returns a float.

### 2.8 `math.factorial(n)`

Returns the factorial of a non-negative integer.

Factorial is the product of all positive integers up to a given number.

\[
n! = n \times (n-1) \times \cdots \times 2 \times 1
\]

By definition:

\[
0! = 1
\]

```python
import math

print(math.factorial(5))  # 120
print(math.factorial(0))  # 1
```

The argument must be a non-negative integer. Invalid values raise an exception.

### 2.9 `math.gcd(*integers)`

Returns the greatest common divisor (GCD) of the supplied integers.

The GCD is the largest positive integer that divides all supplied values without a remainder.

```python
import math

print(math.gcd(12, 18))       # 6
print(math.gcd(24, 36, 60))   # 12
```

`math.gcd()` accepts multiple integer arguments. If no arguments are supplied, it returns `0`.

### 2.10 `math.lcm(*integers)`

Returns the least common multiple (LCM) of the supplied integers.

```python
import math

print(math.lcm(4, 6))       # 12
print(math.lcm(3, 4, 5))    # 60
```

The LCM is the smallest positive integer divisible by all supplied non-zero integers. If any argument is zero, the result is zero.

`math.lcm()` was introduced in Python 3.9.

### 2.11 `math.fmod(x, y)` and `%`

Both can calculate a remainder, but their behavior differs for negative values.

```python
import math

print(math.fmod(-7, 3))
print(-7 % 3)
```

- `math.fmod(x, y)` returns a remainder with the sign of `x`.
- `%` follows Python's modulo rules; the result has the sign of the divisor.

For positive values, both commonly produce the same result. For negative values, understand the difference before choosing one.

### 2.12 `math.remainder(x, y)`

Returns the IEEE 754-style remainder of `x` with respect to `y`.

```python
print(math.remainder(10, 3))
```

This is not the same operation as Python's `%` operator in all cases. It uses the nearest integer to the quotient, with ties handled according to the IEEE 754 rule.

Use it when that specific mathematical definition is required.

### 2.13 `math.modf(x)`

Splits a floating-point number into its fractional and integer parts.

**Return value:** a tuple `(fractional_part, integer_part)`.

```python
import math

fraction, integer = math.modf(12.75)

print(fraction)  # 0.75
print(integer)   # 12.0
```

For negative values, both returned parts retain the sign of the input.

### 2.14 `math.isfinite()`, `math.isinf()`, and `math.isnan()`

These functions check special floating-point values.

```python
import math

print(math.isfinite(10.5))  # True
print(math.isinf(math.inf)) # True
print(math.isnan(math.nan)) # True
```

| Function | Returns `True` when |
|---|---|
| `math.isfinite(x)` | `x` is neither infinity nor NaN |
| `math.isinf(x)` | `x` is positive or negative infinity |
| `math.isnan(x)` | `x` is NaN |

These checks are useful when validating calculated results.

### 2.15 `math.isclose(a, b, rel_tol=1e-09, abs_tol=0.0)`

Checks whether two numbers are close enough within a specified tolerance.

**Syntax:**

```python
math.isclose(a, b, rel_tol=1e-09, abs_tol=0.0)
```

- `a`, `b`: values to compare.
- `rel_tol`: relative tolerance.
- `abs_tol`: absolute tolerance.
- **Return value:** `bool`.

```python
import math

print(0.1 + 0.2 == 0.3)                 # False
print(math.isclose(0.1 + 0.2, 0.3))     # True
```

Floating-point numbers cannot represent every decimal value exactly. Therefore, direct equality comparisons can produce surprising results.

For comparisons near zero, specify a suitable absolute tolerance:

```python
print(math.isclose(0.000001, 0.0, abs_tol=0.00001))
```

Choose tolerances based on the precision required by your application. Do not select an arbitrary tolerance for financial or scientific calculations without understanding its effect.

---

## 3. Logarithmic and Exponential Functions

### 3.1 `math.exp(x)`

Returns Euler's number raised to the power `x`.

\[
e^x
\]

```python
import math

print(math.exp(2))
```

This is useful in mathematical models involving exponential growth and decay.

### 3.2 `math.log(x, base)`

Returns the logarithm of `x` with the specified base. If the base is omitted, it returns the natural logarithm.

**Syntax:**

```python
math.log(x)
math.log(x, base)
```

```python
print(math.log(10))       # Natural logarithm of 10
print(math.log(100, 10))  # Base-10 logarithm: 2.0
```

The input `x` must be positive. The base must be positive and not equal to 1.

### 3.3 `math.log10(x)` and `math.log2(x)`

```python
print(math.log10(1000))  # 3.0
print(math.log2(8))      # 3.0
```

- `log10(x)`: base-10 logarithm.
- `log2(x)`: base-2 logarithm.

These functions are useful in scientific calculations, algorithm analysis, and information theory.

### 3.4 `math.expm1(x)` and `math.log1p(x)`

These functions improve numerical accuracy for values close to zero.

- `math.expm1(x)` calculates \(e^x - 1\).
- `math.log1p(x)` calculates \(\ln(1+x)\).

```python
print(math.expm1(0.000001))
print(math.log1p(0.000001))
```

They can be more accurate than writing `math.exp(x) - 1` or `math.log(1 + x)` for very small values.

---

## 4. Trigonometric Functions

Trigonometric functions are used in geometry, physics, engineering, graphics, and scientific computing.

### 4.1 Radians and degrees

Python's trigonometric functions use **radians**, not degrees.

A full circle is:

\[
360^\circ = 2\pi \text{ radians}
\]

Conversion functions:

- `math.radians(degrees)`: converts degrees to radians.
- `math.degrees(radians)`: converts radians to degrees.

```python
import math

angle_degrees = 90
angle_radians = math.radians(angle_degrees)

print(angle_radians)            # Approximately pi / 2
print(math.degrees(angle_radians))  # 90.0
```

### 4.2 Basic trigonometric functions

| Function | Meaning |
|---|---|
| `math.sin(x)` | Sine of `x` radians |
| `math.cos(x)` | Cosine of `x` radians |
| `math.tan(x)` | Tangent of `x` radians |

```python
import math

angle = math.radians(30)

print(math.sin(angle))
print(math.cos(angle))
print(math.tan(angle))
```

### 4.3 Inverse trigonometric functions

| Function | Meaning |
|---|---|
| `math.asin(x)` | Inverse sine |
| `math.acos(x)` | Inverse cosine |
| `math.atan(x)` | Inverse tangent |
| `math.atan2(y, x)` | Angle from coordinates, accounting for the quadrant |

The inverse sine and cosine functions require inputs in the interval from `-1` to `1`. Their results are in radians.

```python
angle = math.asin(0.5)
print(math.degrees(angle))
```

`atan2(y, x)` is often useful when calculating an angle from a point's coordinates:

```python
angle = math.atan2(1, 1)
print(math.degrees(angle))  # 45.0
```

### 4.4 Hyperbolic functions

The module also provides:

- `math.sinh(x)`
- `math.cosh(x)`
- `math.tanh(x)`
- `math.asinh(x)`
- `math.acosh(x)`
- `math.atanh(x)`

These are hyperbolic counterparts of trigonometric functions and appear in advanced mathematics, physics, and machine learning.

---

## 5. Additional Useful `math` Functions

### 5.1 `math.hypot(*coordinates)`

Calculates the Euclidean length of a vector. With two values, it calculates the hypotenuse of a right-angled triangle.

```python
import math

print(math.hypot(3, 4))  # 5.0
```

For two-dimensional coordinates, this corresponds to:

\[
\sqrt{x^2 + y^2}
\]

It can also accept more than two coordinates.

### 5.2 `math.dist(p, q)`

Calculates the Euclidean distance between two points.

```python
point_a = (2, 3)
point_b = (5, 7)

distance = math.dist(point_a, point_b)
print(distance)  # 5.0
```

Both points must have the same number of dimensions.

### 5.3 `math.prod(iterable, start=1)`

Calculates the product of all values in an iterable.

```python
numbers = [2, 3, 4]
print(math.prod(numbers))  # 24
```

The optional `start` value is multiplied into the result first.

```python
print(math.prod([2, 3, 4], start=10))  # 240
```

`math.prod()` was introduced in Python 3.8.

### 5.4 `math.fsum(iterable)`

Returns an accurate floating-point sum of values in an iterable.

```python
values = [0.1, 0.1, 0.1, 0.1, 0.1]
print(math.fsum(values))
```

`math.fsum()` is designed to reduce loss of precision during floating-point summation. For ordinary integer or simple list summation, the built-in `sum()` is usually sufficient.

### 5.5 `math.copysign(x, y)`

Returns a value with the magnitude of `x` and the sign of `y`.

```python
print(math.copysign(5, -1))  # -5.0
print(math.copysign(-5, 1))  # 5.0
```

### 5.6 `math.frexp(x)` and `math.ldexp(x, i)`

These functions work with the binary representation of floating-point numbers.

- `math.frexp(x)` returns a pair `(m, e)` such that `x == m * 2**e`.
- `math.ldexp(m, e)` performs the reverse operation.

```python
mantissa, exponent = math.frexp(8)
print(mantissa, exponent)

print(math.ldexp(mantissa, exponent))
```

They are useful in specialized numerical work and are not needed for most beginner programs.

---

## 6. The `statistics` Module

### 6.1 What is statistics?

Statistics is the study of collecting, organizing, analyzing, interpreting, and presenting data.

The `statistics` module provides functions for calculating common descriptive statistics.

Descriptive statistics help summarize a dataset. For example, marks of students can be summarized using:

- Mean (average).
- Median (middle value).
- Mode (most frequent value).
- Range.
- Variance.
- Standard deviation.

```python
import statistics

marks = [70, 80, 85, 90, 95]
```

### 6.2 Population and sample

Before calculating variance or standard deviation, understand the difference between a population and a sample.

**Population:** the complete group you want to study.

Example: marks of every student in a particular class.

**Sample:** a subset selected from a population.

Example: marks of 30 students selected from a university containing thousands of students.

This distinction matters because the formulas for population and sample variance are different.

---

## 7. Measures of Central Tendency

Measures of central tendency describe the center or typical value of a dataset.

### 7.1 Mean

The **mean** is the arithmetic average.

\[
\text{Mean} = \frac{\text{Sum of all values}}{\text{Number of values}}
\]

**Function:** `statistics.mean(data)`

- `data`: iterable containing numeric values.
- **Return value:** numeric average.

```python
import statistics

marks = [70, 80, 85, 90, 95]

average = statistics.mean(marks)
print(average)  # 84
```

The mean uses every value in the dataset, so unusually high or low values can affect it significantly.

Example:

```python
values = [10, 12, 13, 15, 100]

print(statistics.mean(values))
```

The value `100` pulls the mean upward.

### 7.2 Median

The **median** is the middle value after sorting the data.

- For an odd number of values, it is the middle value.
- For an even number of values, it is the average of the two middle values.

**Function:** `statistics.median(data)`

```python
import statistics

print(statistics.median([10, 20, 30]))       # 20
print(statistics.median([10, 20, 30, 40]))   # 25
```

The median is less affected by extreme values than the mean.

### 7.3 `median_low()` and `median_high()`

For an even-sized dataset, the ordinary median is the average of the two middle values.

The alternatives return one of the middle values instead.

```python
data = [10, 20, 30, 40]

print(statistics.median(data))       # 25
print(statistics.median_low(data))   # 20
print(statistics.median_high(data))  # 30
```

- `median_low(data)`: returns the lower middle value.
- `median_high(data)`: returns the higher middle value.

### 7.4 `median_grouped(data, interval=1)`

Calculates an estimate of the median for grouped or continuous data when values represent the midpoint of intervals.

```python
data = [1, 2, 2, 3, 4, 4, 4, 5]
print(statistics.median_grouped(data))
```

This function assumes the data follows a grouped-data interpretation. Do not use it as a replacement for `median()` on ordinary raw observations without understanding the assumption.

### 7.5 Mode

The **mode** is the most frequently occurring value.

**Function:** `statistics.mode(data)`

```python
import statistics

marks = [70, 80, 80, 85, 90]
print(statistics.mode(marks))  # 80
```

In modern Python versions, `statistics.mode()` returns the first mode encountered when multiple values share the highest frequency.

### 7.6 `statistics.multimode(data)`

Returns a list of all values that occur with the highest frequency.

```python
data = [1, 1, 2, 2, 3, 4]

print(statistics.multimode(data))  # [1, 2]
```

If all values occur equally often, all values are modes.

### 7.7 Choosing mean, median, or mode

| Measure | Best used for | Limitation |
|---|---|---|
| Mean | Numeric data without extreme distortion | Sensitive to outliers |
| Median | Skewed data or data with outliers | Does not use the exact size of every value in the same way as the mean |
| Mode | Most common value, including categories | There may be multiple modes or no uniquely informative mode |

Example: consider monthly incomes:

```python
incomes = [18000, 20000, 22000, 25000, 200000]
```

The unusually high income increases the mean substantially. The median may better represent a typical income in this small example.

---

## 8. Measures of Dispersion

Measures of dispersion describe how spread out the values are.

### 8.1 Range

The range is the difference between the largest and smallest values.

\[
\text{Range} = \text{Maximum} - \text{Minimum}
\]

```python
marks = [55, 60, 70, 80, 95]

data_range = max(marks) - min(marks)
print(data_range)  # 40
```

Range is easy to calculate, but it depends only on the two extreme values.

### 8.2 Variance

Variance measures how far values are spread from the mean.

Population variance:

\[
\sigma^2 = \frac{\sum (x_i - \mu)^2}{N}
\]

Sample variance:

\[
s^2 = \frac{\sum (x_i - \bar{x})^2}{n-1}
\]

Where:

- \(x_i\): each data value.
- \(\mu\): population mean.
- \(\bar{x}\): sample mean.
- \(N\): population size.
- \(n\): sample size.

Python provides separate functions:

- `statistics.pvariance(data, mu=None)` — population variance.
- `statistics.variance(data, xbar=None)` — sample variance.

```python
import statistics

data = [2, 4, 6, 8, 10]

print(statistics.pvariance(data))
print(statistics.variance(data))
```

Use `pvariance()` when your data represents the complete population. Use `variance()` when your data is a sample used to estimate population variance.

The sample variance uses `n - 1` in the denominator. This is known as Bessel's correction.

### 8.3 Standard deviation

Standard deviation is the square root of variance.

\[
\sigma = \sqrt{\sigma^2}
\]

It expresses spread in the same units as the original data.

Python provides:

- `statistics.pstdev(data, mu=None)` — population standard deviation.
- `statistics.stdev(data, xbar=None)` — sample standard deviation.

```python
import statistics

data = [2, 4, 6, 8, 10]

print(statistics.pstdev(data))
print(statistics.stdev(data))
```

A small standard deviation indicates that values are relatively close to the mean. A large standard deviation indicates greater spread.

### 8.4 Comparing two datasets

Consider two datasets:

```python
group_a = [48, 49, 50, 51, 52]
group_b = [20, 35, 50, 65, 80]
```

Both have the same mean, but the second dataset is more spread out.

```python
import statistics

print(statistics.mean(group_a), statistics.pstdev(group_a))
print(statistics.mean(group_b), statistics.pstdev(group_b))
```

This demonstrates why the mean alone does not describe a dataset completely.

---

## 9. Relationship Between Two Variables

### 9.1 Covariance

Covariance describes whether two variables tend to move together.

- Positive covariance: the variables tend to increase together.
- Negative covariance: when one tends to increase, the other tends to decrease.
- Covariance near zero: little linear co-movement is indicated, though a non-linear relationship may still exist.

Python provides:

- `statistics.covariance(x, y)` — sample covariance.
- `statistics.correlation(x, y)` — Pearson's correlation coefficient.

Both require paired observations of equal length.

```python
import statistics

study_hours = [1, 2, 3, 4, 5]
marks = [40, 50, 60, 70, 80]

print(statistics.covariance(study_hours, marks))
```

Covariance depends on the measurement units, so its magnitude can be difficult to interpret directly.

### 9.2 Correlation

Correlation measures the strength and direction of a linear relationship between two variables.

The Pearson correlation coefficient lies between `-1` and `1`.

- `+1`: perfect positive linear correlation.
- `-1`: perfect negative linear correlation.
- `0`: no linear correlation.

```python
import statistics

study_hours = [1, 2, 3, 4, 5]
marks = [40, 50, 60, 70, 80]

result = statistics.correlation(study_hours, marks)
print(result)
```

Interpretation:

| Correlation | General interpretation |
|---:|---|
| Close to `+1` | Strong positive linear association |
| Close to `-1` | Strong negative linear association |
| Close to `0` | Weak or no linear association |

**Correlation does not imply causation.** Two variables may be correlated without one causing the other. A third variable or coincidence may explain the relationship.

`statistics.correlation()` was introduced in Python 3.10.

### 9.3 Linear regression

`statistics.linear_regression(x, y, *, proportional=False)` calculates the slope and intercept of a least-squares linear regression line.

The fitted line has the form:

\[
y = mx + b
\]

Where:

- `m`: slope.
- `b`: intercept.

```python
import statistics

study_hours = [1, 2, 3, 4, 5]
marks = [40, 50, 60, 70, 80]

slope, intercept = statistics.linear_regression(study_hours, marks)

print("Slope:", slope)
print("Intercept:", intercept)
print("Predicted marks for 6 hours:", slope * 6 + intercept)
```

This is a basic statistical regression tool. It is not a replacement for a complete machine-learning workflow.

The `proportional` parameter, when set to `True`, fits a line constrained to pass through the origin.

---

## 10. Other Useful `statistics` Functions

### 10.1 `statistics.geometric_mean(data)`

Calculates the geometric mean of positive values.

For \(n\) positive values:

\[
GM = \sqrt[n]{x_1 \times x_2 \times \cdots \times x_n}
\]

```python
import statistics

growth_factors = [1.1, 1.2, 1.3]
print(statistics.geometric_mean(growth_factors))
```

Geometric mean is useful for growth rates, ratios, and multiplicative changes. Its inputs must be positive.

### 10.2 `statistics.harmonic_mean(data, weights=None)`

Calculates the harmonic mean.

It is useful for averaging rates when the same quantity is involved, such as average speed over equal-distance journeys.

```python
speeds = [40, 60]
print(statistics.harmonic_mean(speeds))
```

For two equal-distance journeys at 40 km/h and 60 km/h, the harmonic mean gives the appropriate average speed.

### 10.3 `statistics.quantiles(data, n=4, method='exclusive')`

Divides ordered data into `n` intervals and returns the cut points.

```python
data = [10, 20, 30, 40, 50, 60, 70, 80]
print(statistics.quantiles(data, n=4))
```

With `n=4`, the function returns three cut points corresponding to quartiles.

- First quartile (Q1): approximately 25% of observations lie below it.
- Second quartile (Q2): the median.
- Third quartile (Q3): approximately 75% of observations lie below it.

The `method` parameter controls the quantile calculation convention. Understand the selected convention when comparing results across tools.

### 10.4 `statistics.NormalDist`

`NormalDist` represents a normal distribution.

```python
from statistics import NormalDist

distribution = NormalDist(mu=100, sigma=15)

print(distribution.mean)
print(distribution.stdev)
print(distribution.pdf(100))
print(distribution.cdf(100))
```

Useful methods and properties include:

| Member | Purpose |
|---|---|
| `mean` | Mean of the distribution |
| `stdev` | Standard deviation |
| `variance` | Variance |
| `pdf(x)` | Probability density at `x` |
| `cdf(x)` | Cumulative distribution function |
| `inv_cdf(p)` | Inverse cumulative distribution |
| `quantiles(n=4)` | Returns cut points |
| `samples(n, seed=None)` | Generates random samples |

A probability density value is not the probability of one exact continuous value. For a continuous distribution, probabilities are calculated over intervals using areas under the density curve.

---

## 11. Handling Statistical Data Carefully

### 11.1 Empty datasets

Many statistical functions require at least one data point.

```python
import statistics

data = []

# statistics.mean(data)  # Raises StatisticsError
```

Validate the dataset before calculating statistics:

```python
if data:
    print(statistics.mean(data))
else:
    print("No data available")
```

### 11.2 Invalid or non-numeric data

Statistical functions generally expect appropriate numeric inputs. Clean and validate user input before analysis.

```python
raw_values = ["10", "20", "invalid", "30"]

values = []

for item in raw_values:
    try:
        values.append(float(item))
    except ValueError:
        print("Skipping invalid value:", item)

if values:
    print(statistics.mean(values))
```

### 11.3 Floating-point precision

Floating-point arithmetic can introduce small representation errors.

```python
print(0.1 + 0.2)
```

For approximate numerical comparisons, use `math.isclose()` with a tolerance suitable for the problem.

### 11.4 Outliers

An outlier is a value that is unusually far from the rest of the data.

Outliers can strongly affect the mean and standard deviation. The median and interquartile range can be more robust summaries for skewed datasets.

Do not automatically remove an outlier. First investigate whether it is an error, a valid rare observation, or a meaningful event.

### 11.5 Population versus sample functions

Do not mix up these pairs:

| Population | Sample |
|---|---|
| `statistics.pvariance()` | `statistics.variance()` |
| `statistics.pstdev()` | `statistics.stdev()` |

Choose the function based on what your data represents.

---

## 12. Practical Examples

### 12.1 Student marks analyzer

```python
import statistics

marks = [78, 85, 90, 67, 88, 92, 75, 85]

print("Mean:", statistics.mean(marks))
print("Median:", statistics.median(marks))
print("Mode:", statistics.mode(marks))
print("Minimum:", min(marks))
print("Maximum:", max(marks))
print("Range:", max(marks) - min(marks))
print("Population standard deviation:", statistics.pstdev(marks))
```

This program summarizes a list of marks using measures of central tendency and dispersion.

### 12.2 Geometry calculator

```python
import math

radius = float(input("Enter circle radius: "))

if radius < 0:
    print("Radius cannot be negative.")
else:
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius

    print("Area:", area)
    print("Circumference:", circumference)
```

The program uses `math.pi` and the exponent operator.

### 12.3 Distance between two points

```python
import math

x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

distance = math.dist((x1, y1), (x2, y2))

print("Distance:", distance)
```

This calculates the Euclidean distance between two points in a two-dimensional coordinate system.

### 12.4 Compare two groups

```python
import statistics

group_a = [48, 49, 50, 51, 52]
group_b = [20, 35, 50, 65, 80]

for name, data in [("Group A", group_a), ("Group B", group_b)]:
    print(name)
    print("Mean:", statistics.mean(data))
    print("Median:", statistics.median(data))
    print("Standard deviation:", statistics.pstdev(data))
    print()
```

The comparison shows why central tendency and dispersion should be considered together.

### 12.5 Basic relationship analysis

```python
import statistics

study_hours = [1, 2, 3, 4, 5, 6]
marks = [40, 45, 55, 65, 70, 80]

correlation = statistics.correlation(study_hours, marks)
slope, intercept = statistics.linear_regression(study_hours, marks)

print("Correlation:", correlation)
print("Regression slope:", slope)
print("Regression intercept:", intercept)
```

This calculates a linear association and a fitted line. It does not prove that study hours alone caused the marks.

---

## 13. Common Mistakes

### Mistake 1: Using degrees directly in trigonometric functions

Incorrect:

```python
math.sin(90)
```

This calculates the sine of 90 radians, not 90 degrees.

Correct:

```python
math.sin(math.radians(90))
```

### Mistake 2: Confusing `ceil()`, `floor()`, and `trunc()`

These functions behave differently for negative numbers. Remember:

- `ceil()` moves toward positive infinity.
- `floor()` moves toward negative infinity.
- `trunc()` moves toward zero.

### Mistake 3: Using `math.sqrt()` with a negative value

```python
# math.sqrt(-9)  # Raises ValueError
```

Validate the input or use an appropriate complex-number approach if complex results are required.

### Mistake 4: Using `math.pow()` when integer precision is needed

`math.pow()` returns a float. Use `**` or built-in `pow()` for ordinary integer exponentiation.

### Mistake 5: Comparing floating-point values with exact equality

```python
# 0.1 + 0.2 == 0.3
```

Use `math.isclose()` when approximate equality is appropriate.

### Mistake 6: Confusing population and sample variance

Use `pvariance()` for a complete population and `variance()` for a sample.

### Mistake 7: Assuming mean always represents a typical value

Extreme values can pull the mean. Consider the median when data is skewed or contains outliers.

### Mistake 8: Treating correlation as causation

Correlation describes association, not proof of cause and effect.

### Mistake 9: Calculating statistics on an empty list

Check that data is available before calling statistical functions.

### Mistake 10: Treating standard deviation as a percentage

Standard deviation is expressed in the same units as the original data. It is not automatically a percentage.

---

## 14. Best Practices

1. Import only the standard-library modules you need.
2. Use `math` for mathematical operations rather than reimplementing standard formulas unnecessarily.
3. Convert degrees to radians before using trigonometric functions.
4. Use `math.isclose()` for approximate floating-point comparisons.
5. Validate domains before calling functions such as `sqrt()` and `log()`.
6. Use `statistics.mean()`, `median()`, and `mode()` according to the data's characteristics.
7. Decide whether your dataset is a population or a sample before calculating variance and standard deviation.
8. Inspect outliers instead of automatically deleting them.
9. Remember that correlation does not establish causation.
10. Validate missing, empty, and non-numeric data before statistical analysis.
11. Keep units consistent when calculating distances, averages, and other measurements.
12. For larger-scale data analysis, learn specialized tools such as NumPy, pandas, and SciPy after understanding these fundamentals.

---

## 15. Quick Reference

### `math` module

| Function or constant | Purpose |
|---|---|
| `pi`, `e`, `tau` | Mathematical constants |
| `sqrt(x)` | Square root |
| `pow(x, y)` | Floating-point exponentiation |
| `ceil(x)` | Round upward |
| `floor(x)` | Round downward |
| `trunc(x)` | Truncate toward zero |
| `fabs(x)` | Absolute value as float |
| `factorial(n)` | Factorial |
| `gcd(*values)` | Greatest common divisor |
| `lcm(*values)` | Least common multiple |
| `fmod(x, y)` | Floating-point remainder |
| `remainder(x, y)` | IEEE-style remainder |
| `modf(x)` | Split fractional and integer parts |
| `isfinite(x)` | Check finite value |
| `isinf(x)` | Check infinity |
| `isnan(x)` | Check NaN |
| `isclose(a, b)` | Approximate comparison |
| `exp(x)` | Exponential function |
| `log(x, base)` | Logarithm |
| `log10(x)` | Base-10 logarithm |
| `log2(x)` | Base-2 logarithm |
| `radians(x)` | Degrees to radians |
| `degrees(x)` | Radians to degrees |
| `sin(x)`, `cos(x)`, `tan(x)` | Trigonometric functions |
| `asin(x)`, `acos(x)`, `atan(x)` | Inverse trigonometric functions |
| `atan2(y, x)` | Angle from coordinates |
| `hypot(*values)` | Euclidean vector length |
| `dist(p, q)` | Euclidean distance |
| `prod(iterable)` | Product of values |
| `fsum(iterable)` | Accurate floating-point sum |

### `statistics` module

| Function | Purpose |
|---|---|
| `mean(data)` | Arithmetic mean |
| `fmean(data)` | Floating-point arithmetic mean |
| `median(data)` | Median |
| `median_low(data)` | Lower middle value |
| `median_high(data)` | Higher middle value |
| `median_grouped(data)` | Grouped-data median estimate |
| `mode(data)` | A mode |
| `multimode(data)` | All modes |
| `pvariance(data)` | Population variance |
| `variance(data)` | Sample variance |
| `pstdev(data)` | Population standard deviation |
| `stdev(data)` | Sample standard deviation |
| `covariance(x, y)` | Sample covariance |
| `correlation(x, y)` | Pearson correlation |
| `linear_regression(x, y)` | Linear regression slope and intercept |
| `geometric_mean(data)` | Geometric mean |
| `harmonic_mean(data)` | Harmonic mean |
| `quantiles(data, n)` | Quantile cut points |
| `NormalDist(...)` | Normal distribution model |

---

## 16. Practical Tasks for Day 22

Complete these tasks in your `practice.py` file. Try to implement each program yourself before looking up a solution.

### Task 1: Mathematical Calculator

Create a calculator that accepts two numbers and supports:

- Addition, subtraction, multiplication, and division.
- Exponentiation.
- Square root of a non-negative number.
- Floor and ceiling operations.
- Absolute value.

Validate inputs and handle division by zero.

Concepts: `math.sqrt()`, `ceil()`, `floor()`, `fabs()`, operators, conditionals, exception handling.

### Task 2: Geometry Calculator

Create a menu-driven geometry calculator that calculates:

- Area and circumference of a circle.
- Area and perimeter of a rectangle.
- Area of a triangle.
- Hypotenuse of a right-angled triangle.

Validate dimensions before calculating.

Concepts: `math.pi`, `math.sqrt()`, `math.hypot()`, formulas, input validation.

### Task 3: GCD and LCM Calculator

Create a program that:

- Accepts two or more integers.
- Calculates their GCD.
- Calculates their LCM.
- Displays the results.

Extension: Compare `math.gcd()` with your own implementation using a loop.

Concepts: `math.gcd()`, `math.lcm()`, loops, functions.

### Task 4: Student Marks Statistics

Create a program that accepts marks for multiple students and calculates:

- Mean.
- Median.
- Mode or modes.
- Minimum and maximum.
- Range.
- Population variance and standard deviation.

Validate marks and handle an empty dataset.

Concepts: `statistics`, lists, validation, exception handling.

### Task 5: Population vs Sample Analysis

Create two datasets and calculate:

- Population variance and standard deviation.
- Sample variance and standard deviation.

Explain why the values differ.

Concepts: `pvariance()`, `variance()`, `pstdev()`, `stdev()`.

### Task 6: Outlier and Median Comparison

Create a program that:

- Accepts a list of numeric values.
- Calculates the mean and median.
- Adds an unusually large value to the data.
- Calculates the mean and median again.
- Displays how each measure changed.

Concepts: `statistics.mean()`, `statistics.median()`, list operations.

### Task 7: Study Hours and Marks Analysis

Create a program that accepts paired study-hour and mark values and calculates:

- Covariance.
- Correlation.
- Linear regression slope and intercept.
- Predicted marks for a given number of study hours.

Explain why correlation does not prove causation.

Concepts: `statistics.covariance()`, `correlation()`, `linear_regression()`.

### Task 8: Distance Calculator

Create a program that:

- Accepts coordinates for two points.
- Calculates their Euclidean distance.
- Supports both two-dimensional and three-dimensional coordinates.

Concepts: `math.dist()`, tuples, lists, input validation.

### Task 9: Number Properties Analyzer

Create a program that accepts an integer and displays:

- Its factorial, if the input is non-negative.
- Its square root, if the input is non-negative.
- Whether it is even or odd.
- Its absolute value.
- Its logarithm, if the input is positive.

Concepts: `math.factorial()`, `sqrt()`, `fabs()`, `log()`, validation.

### Task 10: Normal Distribution Explorer

Create a program using `statistics.NormalDist` that:

- Creates a normal distribution using a user-provided mean and standard deviation.
- Displays the mean, variance, and standard deviation.
- Calculates the cumulative probability for a given value.
- Calculates a value corresponding to a supplied cumulative probability.

Concepts: `NormalDist`, `cdf()`, `inv_cdf()`, input validation.

---

## 17. Independent Practice Questions

These questions are for additional practice. Implement them independently in `practice.py` or in separate files inside the Day 22 folder.

### Beginner

1. Calculate the square root of a number using `math.sqrt()`.
2. Calculate the square and cube of a number.
3. Demonstrate the difference between `ceil()`, `floor()`, and `trunc()`.
4. Convert a degree value into radians.
5. Convert a radian value into degrees.
6. Calculate the area and circumference of a circle.
7. Calculate the hypotenuse of a right-angled triangle.
8. Calculate the factorial of a number using `math.factorial()`.
9. Find the GCD of two integers.
10. Find the LCM of two integers.
11. Calculate the distance between two two-dimensional points.
12. Check whether a floating-point number is finite, infinite, or NaN.

### Intermediate

13. Build a menu-driven scientific calculator using the `math` module.
14. Calculate mean, median, and mode for a list of marks.
15. Find all modes in a dataset using `multimode()`.
16. Calculate the range of a dataset.
17. Calculate population variance and sample variance for the same data.
18. Calculate population and sample standard deviations.
19. Compare mean and median before and after adding an outlier.
20. Calculate quartiles using `statistics.quantiles()`.
21. Calculate the geometric mean of a list of positive values.
22. Calculate the harmonic mean of a list of positive values.
23. Compare `sum()` with `math.fsum()` for floating-point values.
24. Demonstrate the difference between `%`, `math.fmod()`, and `math.remainder()` using positive and negative values.
25. Use `math.isclose()` to compare two floating-point calculations.

### Advanced

26. Build a student performance analyzer that reports central tendency and dispersion.
27. Compare the consistency of two groups using their standard deviations.
28. Calculate covariance and correlation for two related datasets.
29. Fit a linear regression line and make a prediction for a new input.
30. Create a program that analyzes the relationship between study hours and marks.
31. Build a coordinate distance calculator that supports multiple dimensions.
32. Use `NormalDist` to calculate cumulative probabilities for a normal distribution.
33. Use `NormalDist.inv_cdf()` to find a value for a given cumulative probability.
34. Create a data validation routine that removes or reports invalid numeric entries before analysis.
35. Build a report that compares mean, median, mode, range, variance, and standard deviation.
36. Write your own GCD algorithm and compare its result with `math.gcd()`.
37. Write your own factorial function and compare it with `math.factorial()`.
38. Demonstrate how an outlier affects mean, median, and standard deviation.
39. Create a calculator that handles invalid mathematical domains and division by zero safely.
40. Explain when mean, median, and mode are appropriate choices for summarizing data.

---

## 18. Interview and Revision Questions

1. What is the purpose of Python's `math` module?
2. What is the difference between `math.sqrt()` and the exponent operator?
3. What does `math.pi` represent?
4. What is the difference between `ceil()` and `floor()`?
5. How does `math.trunc()` behave with negative numbers?
6. What is the difference between `math.pow()` and the `**` operator?
7. What is factorial, and what is the value of `0!`?
8. What is the difference between GCD and LCM?
9. What is the difference between `math.fmod()` and `%`?
10. What is NaN, and how can it be checked in Python?
11. Why should floating-point values not always be compared using `==`?
12. What is the purpose of `math.isclose()`?
13. Why do Python's trigonometric functions use radians?
14. What is the difference between `math.log()` and `math.log10()`?
15. What is the purpose of `math.hypot()`?
16. What is the difference between `math.dist()` and `math.hypot()`?
17. What is the purpose of the `statistics` module?
18. What is descriptive statistics?
19. What is the mean?
20. What is the median?
21. What is the mode?
22. What is the difference between `median_low()` and `median_high()`?
23. What is an outlier?
24. How can an outlier affect the mean and median?
25. What is range?
26. What is variance?
27. What is standard deviation?
28. What is the difference between population variance and sample variance?
29. Why does sample variance use `n - 1`?
30. What is the difference between `variance()` and `pvariance()`?
31. What is the difference between `stdev()` and `pstdev()`?
32. What is covariance?
33. What is correlation?
34. What is the range of Pearson's correlation coefficient?
35. Does correlation imply causation? Explain.
36. What does `statistics.linear_regression()` return?
37. What is the difference between arithmetic mean and geometric mean?
38. When is harmonic mean useful?
39. What are quartiles?
40. What does `NormalDist.cdf()` calculate?

---

## 19. Quick Summary

- The `math` module provides mathematical functions and constants.
- `sqrt()` calculates square roots; `factorial()` calculates factorials.
- `ceil()`, `floor()`, and `trunc()` have different rounding behavior.
- `gcd()` and `lcm()` calculate greatest common divisor and least common multiple.
- `log()`, `log10()`, `log2()`, and `exp()` support logarithmic and exponential calculations.
- Python's trigonometric functions use radians; use `radians()` and `degrees()` for conversion.
- `hypot()` calculates vector length, while `dist()` calculates distance between points.
- `isclose()` helps compare floating-point values approximately.
- The `statistics` module provides descriptive statistical calculations.
- Mean, median, and mode describe central tendency.
- Range, variance, and standard deviation describe dispersion.
- Use population functions for a complete population and sample functions for a sample.
- Covariance and correlation describe relationships between variables.
- Correlation does not prove causation.
- `NormalDist` provides tools for working with normal distributions.

**Most important concepts:** Understand when to use mean versus median, population versus sample statistics, and why standard deviation and correlation provide information that an average alone cannot.
