"""
math_statistics_practice.py
---------------------------
40 coding demos on the math and statistics modules, plus all 40 interview and
revision questions with short answers and live examples.

  Beginner                 (Q1-12)
  Intermediate             (Q13-25)
  Advanced                 (Q26-40)
  Interview & revision     (Q41-80 = interview questions 1-40)

"""

import math
import random
import statistics
import sys
import textwrap
from statistics import NormalDist, StatisticsError

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("Beginner", 1, 12),
    ("Intermediate", 13, 25),
    ("Advanced", 26, 40),
    ("Interview & Revision (question number = menu number - 40)", 41, 80),
]


def question(number, title):
    """Register a function as demo `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  HELPERS
# ======================================================================
def fmt(value, digits=10):
    """Whole numbers without '.0'; other numbers with `digits` significant digits."""
    if isinstance(value, int):
        return str(value)
    if math.isfinite(value) and value == int(value) and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.{digits}g}"


def clean(value):
    """Round away floating-point noise such as 1.2246e-16 and avoid -0."""
    result = round(value, 12)
    return 0.0 if result == 0 else result


def ask_float(prompt, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            number = float(text)
        except ValueError:
            print(f"  '{text}' is not a number.")
            continue
        if math.isfinite(number):
            return number
        print("  Please enter a finite number.")


def parse_numbers(text, cast=float):
    """Split on commas/spaces and convert. Returns (values, bad_tokens)."""
    values, bad = [], []
    for token in text.replace(",", " ").split():
        try:
            value = cast(token)
        except ValueError:
            bad.append(token)
            continue
        if isinstance(value, float) and not math.isfinite(value):
            bad.append(token)
        else:
            values.append(value)
    return values, bad


MARKS = [85, 90, 78, 90, 72, 88, 90, 65, 78]


# ======================================================================
#  BEGINNER
# ======================================================================
@question(1, "Square root with math.sqrt()")
def q1():
    for number in (144, 2, 0):
        print(f"sqrt({number}) = {math.sqrt(number)}")
    try:
        math.sqrt(-4)
    except ValueError as err:
        print("sqrt(-4) -> ValueError:", err)


@question(2, "Square and cube of a number")
def q2():
    for number in (5, -3, 2.5):
        print(f"{number}: square = {number ** 2}, cube = {number ** 3}  (math.pow: {math.pow(number, 2)}, {math.pow(number, 3)})")


@question(3, "ceil(), floor() and trunc()")
def q3():
    print(f"{'x':>6}{'ceil':>7}{'floor':>7}{'trunc':>7}")
    for x in (3.2, 3.7, -3.2, -3.7, 5.0):
        print(f"{x:>6}{math.ceil(x):>7}{math.floor(x):>7}{math.trunc(x):>7}")
    print("ceil goes toward +infinity, floor toward -infinity, trunc toward zero.")


@question(4, "Degrees to radians")
def q4():
    for degrees in (0, 30, 45, 90, 180, 360):
        print(f"{degrees:>3} degrees = {math.radians(degrees):.6f} radians   (by hand: {degrees * math.pi / 180:.6f})")


@question(5, "Radians to degrees")
def q5():
    for radians in (0, math.pi / 6, math.pi / 2, math.pi, 2 * math.pi):
        print(f"{radians:.6f} radians = {math.degrees(radians):.2f} degrees")


@question(6, "Area and circumference of a circle")
def q6():
    radius = 7
    print(f"Radius        : {radius}")
    print(f"Area          : pi * r^2 = {math.pi * radius ** 2:.4f}")
    print(f"Circumference : 2 * pi * r = {2 * math.pi * radius:.4f}")


@question(7, "Hypotenuse of a right triangle")
def q7():
    for a, b in ((3, 4), (5, 12), (1, 1)):
        print(f"legs {a} and {b} -> hypotenuse {math.hypot(a, b):.4f}")


@question(8, "Factorial with math.factorial()")
def q8():
    for n in (0, 1, 5, 10, 20):
        print(f"{n}! = {math.factorial(n):,}")
    try:
        math.factorial(-3)
    except ValueError as err:
        print("(-3)! -> ValueError:", err)


@question(9, "GCD of two integers")
def q9():
    for a, b in ((48, 18), (17, 5), (100, 75)):
        print(f"gcd({a}, {b}) = {math.gcd(a, b)}")


@question(10, "LCM of two integers")
def q10():
    for a, b in ((4, 6), (21, 6), (7, 5)):
        print(f"lcm({a}, {b}) = {math.lcm(a, b)}   (check: gcd * lcm = {math.gcd(a, b) * math.lcm(a, b)} = {a * b})")


@question(11, "Distance between two 2D points")
def q11():
    p, q = (1, 2), (4, 6)
    print(f"Distance from {p} to {q}: {math.dist(p, q)}")
    print("Formula check:", math.sqrt((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2))


@question(12, "Finite, infinite or NaN?")
def q12():
    for value in (1.5, float("inf"), float("-inf"), float("nan"), 1e308 * 10):
        kind = "NaN" if math.isnan(value) else "infinite" if math.isinf(value) else "finite"
        print(f"{value!r:>6} -> {kind}")
    nan = float("nan")
    print("nan == nan:", nan == nan, "<- NaN is never equal to itself; use math.isnan()")


# ======================================================================
#  INTERMEDIATE
# ======================================================================
def sine_degrees(x):
    return math.sin(math.radians(x))


def cosine_degrees(x):
    return math.cos(math.radians(x))


def tangent_degrees(x):
    if x % 180 == 90:
        raise ValueError("tan is undefined at 90 degrees (and 270, ...)")
    return math.tan(math.radians(x))


def checked_factorial(x):
    if x != int(x) or x < 0:
        raise ValueError("factorial needs a non-negative whole number")
    return math.factorial(int(x))


SCIENTIFIC_OPERATIONS = {
    "1": ("Square root", 1, math.sqrt), "2": ("Power x^y", 2, math.pow),
    "3": ("Sine (degrees)", 1, sine_degrees), "4": ("Cosine (degrees)", 1, cosine_degrees),
    "5": ("Tangent (degrees)", 1, tangent_degrees), "6": ("Natural log ln(x)", 1, math.log),
    "7": ("Log base 10", 1, math.log10), "8": ("Factorial", 1, checked_factorial),
    "9": ("Ceiling", 1, math.ceil), "10": ("Floor", 1, math.floor),
    "11": ("Degrees to radians", 1, math.radians), "12": ("Radians to degrees", 1, math.degrees),
    "13": ("Absolute value", 1, math.fabs), "14": ("Show pi, e and tau", 0, None),
}


@question(13, "Scientific calculator (menu)")
def q13():
    while True:
        print()
        for key, (label, _, _) in SCIENTIFIC_OPERATIONS.items():
            print(f"  {key:>2}. {label}")
        print("   0. Back")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice not in SCIENTIFIC_OPERATIONS:
            print("  Invalid choice.")
            continue
        label, arguments, function = SCIENTIFIC_OPERATIONS[choice]
        if arguments == 0:
            print(f"  pi = {math.pi}\n  e  = {math.e}\n  tau = {math.tau}")
            continue
        values = [ask_float("  x: " if arguments == 1 else f"  {'xy'[i]}: ") for i in range(arguments)]
        try:
            result = function(*values)
            print(f"  {label}: {fmt(clean(result)) if isinstance(result, float) else result}")
        except (ValueError, OverflowError, ZeroDivisionError) as err:
            print("  Error:", err)


@question(14, "Mean, median and mode of marks")
def q14():
    print("Marks :", MARKS)
    print("Mean  :", round(statistics.mean(MARKS), 2))
    print("Median:", statistics.median(MARKS))
    print("Mode  :", statistics.mode(MARKS))


@question(15, "All modes with multimode()")
def q15():
    for data in ([1, 2, 2, 3, 3, 4], [5, 5, 5, 1], [1, 2, 3], []):
        print(f"{data!s:<22} -> modes: {statistics.multimode(data)}")
    print("If every value appears equally often, they are all modes; an empty list gives [].")


@question(16, "Range of a dataset")
def q16():
    print("Marks:", MARKS)
    print(f"Range = max - min = {max(MARKS)} - {min(MARKS)} = {max(MARKS) - min(MARKS)}")


@question(17, "Population vs sample variance")
def q17():
    data = [72, 85, 90, 66, 78]
    print("Data:", data)
    print("Population variance (pvariance):", round(statistics.pvariance(data), 3), "(divides by n = 5)")
    print("Sample variance (variance)      :", round(statistics.variance(data), 3), "(divides by n - 1 = 4)")


@question(18, "Population vs sample standard deviation")
def q18():
    data = [72, 85, 90, 66, 78]
    print("Data:", data)
    print("Population std dev (pstdev):", round(statistics.pstdev(data), 3))
    print("Sample std dev (stdev)     :", round(statistics.stdev(data), 3))


@question(19, "Mean and median before/after an outlier")
def q19():
    data = [52, 55, 58, 60, 61, 63, 65]
    with_outlier = data + [500]
    for label, values in (("Before", data), ("After ", with_outlier)):
        print(f"{label}: mean = {statistics.mean(values):7.2f}, median = {statistics.median(values):5.1f}   {values}")


@question(20, "Quartiles with quantiles()")
def q20():
    data = [4, 7, 9, 10, 12, 15, 17, 20, 22, 25, 40]
    q1_, q2_, q3_ = statistics.quantiles(data, n=4)
    print("Data:", data)
    print(f"Q1 = {q1_}, Q2 (median) = {q2_}, Q3 = {q3_}   (default 'exclusive' method)")
    print("Inclusive method:", statistics.quantiles(data, n=4, method="inclusive"))
    iqr = q3_ - q1_
    print(f"IQR = {iqr}; outlier fences: below {q1_ - 1.5 * iqr} or above {q3_ + 1.5 * iqr}")


@question(21, "Geometric mean")
def q21():
    growth = [1.10, 1.20, 0.95]                      # +10%, +20%, -5%
    gm = statistics.geometric_mean(growth)
    print("Yearly growth factors:", growth)
    print(f"Geometric mean: {gm:.5f}  (average growth {gm - 1:.2%} per year)")
    print(f"Arithmetic mean: {statistics.mean(growth):.5f}  <- slightly overstates the real compound growth")
    try:
        statistics.geometric_mean([2, -1])
    except StatisticsError as err:
        print("Negative values are not allowed:", err)


@question(22, "Harmonic mean")
def q22():
    speeds = [60, 40]                                # same distance each way
    print("Out at 60 km/h, back at 40 km/h (equal distances)")
    print("Harmonic mean (true average speed):", round(statistics.harmonic_mean(speeds), 2), "km/h")
    print("Arithmetic mean (wrong here)      :", statistics.mean(speeds), "km/h")


@question(23, "sum() vs math.fsum()")
def q23():
    values = [0.1] * 10
    print("sum  :", sum(values))
    print("fsum :", math.fsum(values))
    print("sum == 1.0:", sum(values) == 1.0, "| fsum == 1.0:", math.fsum(values) == 1.0)
    print("fsum tracks lost low-order bits and returns the correctly rounded total.")


@question(24, "%, fmod() and remainder()")
def q24():
    print(f"{'a, b':<10}{'a % b':>8}{'fmod':>8}{'remainder':>11}")
    for a, b in ((7, 3), (-7, 3), (7, -3), (-7, -3), (7, 4), (5.5, 2)):
        print(f"{f'{a}, {b}':<10}{a % b:>8}{math.fmod(a, b):>8}{math.remainder(a, b):>11}")
    print("%: sign follows the divisor | fmod: sign follows the dividend | remainder: a - n*b, with n the nearest integer to a/b")


@question(25, "Comparing floats with math.isclose()")
def q25():
    total = 0.1 + 0.2
    print("0.1 + 0.2 =", repr(total))
    print("== 0.3             :", total == 0.3)
    print("isclose(total, 0.3):", math.isclose(total, 0.3))
    print("isclose(1e-10, 0)  :", math.isclose(1e-10, 0), "<- near zero a relative test fails")
    print("with abs_tol=1e-9  :", math.isclose(1e-10, 0, abs_tol=1e-9))


# ======================================================================
#  ADVANCED
# ======================================================================
@question(26, "Student performance analyzer")
def q26():
    scores = {"Asha": 88, "Ravi": 72, "Meena": 95, "John": 58, "Priya": 80, "Kiran": 72, "Sara": 91, "Omar": 45}
    values = list(scores.values())
    q1_, q2_, q3_ = statistics.quantiles(values, n=4)
    mean = statistics.mean(values)
    print("Central tendency")
    print(f"  Mean {mean:.2f} | Median {statistics.median(values)} | Mode {statistics.multimode(values)}")
    print("Dispersion")
    print(f"  Range {max(values) - min(values)} | Std dev {statistics.pstdev(values):.2f} | "
          f"Variance {statistics.pvariance(values):.2f} | IQR {q3_ - q1_:.2f}")
    top = max(scores, key=scores.get)
    bottom = min(scores, key=scores.get)
    print(f"Top: {top} ({scores[top]}) | Lowest: {bottom} ({scores[bottom]})")
    print("Below average:", ", ".join(f"{n} ({m})" for n, m in scores.items() if m < mean))
    print("Needs support (below Q1):", ", ".join(n for n, m in scores.items() if m < q1_))


@question(27, "Which group is more consistent?")
def q27():
    groups = {"Group A": [70, 72, 71, 69, 73, 70], "Group B": [50, 90, 60, 95, 40, 85]}
    print(f"{'':<9}{'Mean':>7}{'Std dev':>9}{'CV':>8}")
    for name, data in groups.items():
        mean, sd = statistics.mean(data), statistics.pstdev(data)
        print(f"{name:<9}{mean:>7.2f}{sd:>9.2f}{sd / mean:>8.1%}")
    print("Similar averages, but Group A's smaller standard deviation means more consistent results.")
    print("(CV = coefficient of variation = std dev / mean; it compares spread across different scales.)")


def need_regression():
    if not hasattr(statistics, "linear_regression"):
        print("This demo needs Python 3.10 or newer.")
        return False
    return True


@question(28, "Covariance and correlation")
def q28():
    if not need_regression():
        return
    temperature = [22, 25, 27, 30, 32, 35, 36]
    sales = [120, 150, 170, 210, 240, 300, 310]
    print("Temperature:", temperature)
    print("Ice-cream sales:", sales)
    print(f"Covariance : {statistics.covariance(temperature, sales):.2f}   (positive: they rise together)")
    r = statistics.correlation(temperature, sales)
    strength = "very strong" if abs(r) > 0.9 else "strong" if abs(r) > 0.7 else "moderate" if abs(r) > 0.4 else "weak"
    print(f"Correlation: {r:.4f}   ({strength} {'positive' if r > 0 else 'negative'} linear relationship)")


@question(29, "Linear regression and prediction")
def q29():
    if not need_regression():
        return
    area = [50, 60, 70, 80, 90, 100]                  # square metres
    price = [30, 36, 43, 47, 55, 60]                  # lakhs
    result = statistics.linear_regression(area, price)
    print("Returned:", result)
    print(f"Line: price = {result.slope:.4f} * area + {result.intercept:.4f}")
    for new_area in (75, 120):
        note = "" if min(area) <= new_area <= max(area) else "   (outside the data: extrapolation)"
        print(f"Predicted price for {new_area} m2: {result.slope * new_area + result.intercept:.1f} lakhs{note}")


@question(30, "Study hours vs marks relationship")
def q30():
    if not need_regression():
        return
    hours = [1, 2, 3, 4, 5, 6, 7, 8]
    marks = [48, 52, 58, 61, 67, 70, 78, 82]
    slope, intercept = statistics.linear_regression(hours, marks)
    r = statistics.correlation(hours, marks)
    print(f"Correlation r = {r:.4f}, r squared = {r * r:.3f} (about {r * r:.0%} of the variation in marks is explained)")
    print(f"Line: marks = {slope:.2f} * hours + {intercept:.2f}")
    print(f"\n{'Hours':>5}{'Actual':>8}{'Predicted':>11}{'Residual':>10}")
    for h, m in zip(hours, marks):
        predicted = slope * h + intercept
        print(f"{h:>5}{m:>8}{predicted:>11.1f}{m - predicted:>+10.1f}")
    print("\nCorrelation shows association only; it does not prove study time CAUSES the marks.")


@question(31, "Distance calculator (any dimension)")
def q31():
    while True:
        text = input("Number of dimensions (1-10, Enter = 3): ").strip() or "3"
        if text.isdigit() and 1 <= int(text) <= 10:
            dimensions = int(text)
            break
        print("  Enter a whole number from 1 to 10.")
    points = []
    for label in ("Point 1", "Point 2"):
        while True:
            values, bad = parse_numbers(input(f"{label} ({dimensions} numbers): "))
            if bad or len(values) != dimensions:
                print(f"  Please enter exactly {dimensions} numbers.")
                continue
            points.append(tuple(values))
            break
    print(f"\nEuclidean distance in {dimensions}D: {math.dist(*points):.6f}")
    print("Manhattan distance (for comparison):", fmt(sum(abs(a - b) for a, b in zip(*points))))


@question(32, "NormalDist: cumulative probabilities")
def q32():
    iq = NormalDist(mu=100, sigma=15)
    print("IQ scores ~ N(100, 15)")
    print(f"P(IQ <= 115)        = {iq.cdf(115):.4f}")
    print(f"P(IQ > 130)         = {1 - iq.cdf(130):.4f}")
    print(f"P(85 < IQ < 115)    = {iq.cdf(115) - iq.cdf(85):.4f}  (within one standard deviation)")


@question(33, "NormalDist.inv_cdf(): value for a probability")
def q33():
    exam = NormalDist(mu=60, sigma=12)
    print("Exam marks ~ N(60, 12)")
    print(f"90th percentile mark      : {exam.inv_cdf(0.90):.2f}")
    print(f"Median (50th percentile)  : {exam.inv_cdf(0.50):.2f}")
    low, high = exam.inv_cdf(0.025), exam.inv_cdf(0.975)
    print(f"Middle 95% of students    : {low:.2f} to {high:.2f}")
    print(f"Check: cdf({exam.inv_cdf(0.90):.2f}) = {exam.cdf(exam.inv_cdf(0.90)):.2f}")


def clean_numbers(raw, low=None, high=None):
    """Return (valid_numbers, [(entry, reason), ...]) without crashing on bad input."""
    valid, rejected = [], []
    for entry in raw:
        if isinstance(entry, bool) or entry is None:
            rejected.append((entry, "not a number"))
            continue
        try:
            number = float(str(entry).strip())
        except ValueError:
            rejected.append((entry, "not a number"))
            continue
        if math.isnan(number):
            rejected.append((entry, "NaN"))
        elif math.isinf(number):
            rejected.append((entry, "infinite"))
        elif low is not None and number < low:
            rejected.append((entry, f"below {low}"))
        elif high is not None and number > high:
            rejected.append((entry, f"above {high}"))
        else:
            valid.append(number)
    return valid, rejected


@question(34, "Data validation before analysis")
def q34():
    raw = ["85", "90", "abc", "", "  72 ", "105", "-5", "nan", "inf", "78.5", None, True, "91"]
    valid, rejected = clean_numbers(raw, low=0, high=100)
    print("Raw entries:", raw)
    print(f"\nAccepted ({len(valid)}):", valid)
    print(f"Rejected ({len(rejected)}):")
    for entry, reason in rejected:
        print(f"   {entry!r:<8} -> {reason}")
    if valid:
        print(f"\nAnalysis of the clean data: mean {statistics.mean(valid):.2f}, median {statistics.median(valid)}")
    else:
        print("\nNo valid data left to analyse.")


@question(35, "Comparison report: mean, median, mode, range, variance, stdev")
def q35():
    datasets = {
        "Symmetric": [70, 72, 74, 74, 76, 78],
        "Skewed": [10, 12, 12, 13, 15, 90],
        "Bimodal": [20, 20, 21, 80, 80, 81],
    }
    print(f"{'':<11}{'Mean':>8}{'Median':>8}{'Mode':>10}{'Range':>7}{'Variance':>10}{'Std dev':>9}")
    for name, data in datasets.items():
        modes = statistics.multimode(data)
        mode_text = ",".join(fmt(m) for m in modes[:2]) + ("+" if len(modes) > 2 else "")
        print(f"{name:<11}{statistics.mean(data):>8.2f}{statistics.median(data):>8.1f}{mode_text:>10}"
              f"{max(data) - min(data):>7}{statistics.pvariance(data):>10.2f}{statistics.pstdev(data):>9.2f}")


def gcd_euclid(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def gcd_recursive(a, b):
    return abs(a) if b == 0 else gcd_recursive(b, a % b)


@question(36, "Own GCD vs math.gcd()")
def q36():
    rng = random.Random(1)
    pairs = [(48, 18), (0, 5), (7, 0), (0, 0), (-12, 18), (17, 5)] + [(rng.randint(-1000, 1000), rng.randint(-1000, 1000)) for _ in range(500)]
    mismatches = [(a, b) for a, b in pairs if not (gcd_euclid(a, b) == gcd_recursive(a, b) == math.gcd(a, b))]
    for a, b in pairs[:6]:
        print(f"gcd({a}, {b}): loop {gcd_euclid(a, b)} | recursive {gcd_recursive(a, b)} | math.gcd {math.gcd(a, b)}")
    print(f"\nTested {len(pairs)} pairs; mismatches: {len(mismatches)}")


def factorial_loop(n):
    if n < 0 or n != int(n):
        raise ValueError("factorial() only accepts non-negative integers")
    result = 1
    for factor in range(2, int(n) + 1):
        result *= factor
    return result


def factorial_recursive(n):
    if n < 0 or n != int(n):
        raise ValueError("factorial() only accepts non-negative integers")
    return 1 if n <= 1 else n * factorial_recursive(n - 1)


@question(37, "Own factorial vs math.factorial()")
def q37():
    ok = all(factorial_loop(n) == factorial_recursive(n) == math.factorial(n) for n in range(0, 200))
    print("n = 0..199, loop == recursive == math.factorial:", ok)
    for n in (0, 1, 5, 20):
        print(f"{n}! = {factorial_loop(n):,}")
    print("100! has", len(str(factorial_loop(100))), "digits and matches math:", factorial_loop(100) == math.factorial(100))
    for bad in (-1, 2.5):
        try:
            factorial_loop(bad)
        except ValueError as err:
            print(f"factorial({bad}) -> ValueError: {err}")


@question(38, "Outlier effect on mean, median and stdev")
def q38():
    data = [52, 55, 58, 60, 61, 63, 65]
    after = data + [500]
    print(f"{'':<8}{'Mean':>9}{'Median':>9}{'Std dev':>10}")
    for label, values in (("Before", data), ("After", after)):
        print(f"{label:<8}{statistics.mean(values):>9.2f}{statistics.median(values):>9.2f}{statistics.stdev(values):>10.2f}")
    ratio = statistics.stdev(after) / statistics.stdev(data)
    print(f"\nThe standard deviation grew about {ratio:.0f}x and the mean jumped, while the median barely moved.")


SAFE_OPERATIONS = {
    "sqrt": (1, math.sqrt), "log": (1, math.log), "log10": (1, math.log10),
    "acos": (1, math.acos), "asin": (1, math.asin), "atanh": (1, math.atanh),
    "factorial": (1, lambda x: math.factorial(int(x)) if x == int(x) else math.factorial(-1)),
    "divide": (2, lambda a, b: a / b), "mod": (2, lambda a, b: a % b),
    "floordiv": (2, lambda a, b: a // b), "pow": (2, math.pow), "exp": (1, math.exp),
}


def safe_calc(operation, *values):
    """Return (True, result) or (False, friendly_message). Never raises for math errors."""
    if operation not in SAFE_OPERATIONS:
        return False, f"unknown operation '{operation}'"
    arguments, function = SAFE_OPERATIONS[operation]
    if len(values) != arguments:
        return False, f"{operation} needs {arguments} number{'s' if arguments != 1 else ''}"
    try:
        return True, function(*values)
    except ZeroDivisionError:
        return False, "division by zero is undefined"
    except OverflowError:
        return False, "the result is too large"
    except ValueError:
        return False, "outside the function's domain"


@question(39, "Safe calculator (domain errors, divide by zero)")
def q39():
    cases = [("sqrt", -4), ("log", 0), ("log", -2), ("log10", 100), ("acos", 2), ("asin", 0.5),
             ("atanh", 1), ("factorial", -3), ("factorial", 2.5), ("divide", 8, 0), ("mod", 5, 0),
             ("floordiv", 7, 0), ("pow", 0, -1), ("pow", -8, 0.5), ("exp", 1000), ("divide", 9, 3)]
    for operation, *values in cases:
        ok, result = safe_calc(operation, *values)
        shown = ", ".join(fmt(float(v)) for v in values)
        print(f"{operation}({shown}) -> {fmt(float(result)) if ok else 'ERROR: ' + result}")
    print("\nTry your own, e.g. 'log -5' or 'divide 4 0' (blank to stop). Operations:", ", ".join(SAFE_OPERATIONS))
    while True:
        text = input("calc> ").strip()
        if not text:
            break
        name, *numbers = text.split()
        values, bad = parse_numbers(" ".join(numbers))
        if bad:
            print("  Not numbers:", ", ".join(bad))
            continue
        ok, result = safe_calc(name.lower(), *values)
        print("  =", fmt(float(result)) if ok else f"ERROR: {result}")


@question(40, "When to use mean, median or mode")
def q40():
    salaries = [28, 30, 31, 33, 35, 36, 38, 40, 45, 400]          # thousands per month
    shoe_sizes = [6, 7, 7, 8, 8, 8, 9, 9, 10]
    marks = [68, 70, 71, 72, 72, 73, 74, 75, 77]
    print(f"Salaries (skewed by one huge value): mean {statistics.mean(salaries):.1f}, median {statistics.median(salaries)}")
    print(f"Shoe sizes (what stock to order)   : mean {statistics.mean(shoe_sizes):.2f}, mode {statistics.mode(shoe_sizes)}")
    print(f"Exam marks (symmetric)             : mean {statistics.mean(marks):.2f}, median {statistics.median(marks)}")
    print("""
Guidelines
  Mean   : best for numeric data that is roughly symmetric with no extreme outliers; uses every
           value and is the base for variance and many other tools.
  Median : best for skewed data or data with outliers (salaries, house prices); also fine for
           ordered categories. It is the middle of the sorted values.
  Mode   : best for the most common category or value (shoe sizes, favourite colour, most-sold
           item); the only one of the three that works for non-numeric categories.
  Report more than one when they disagree: a big gap between mean and median signals skew.""")


# ======================================================================
#  INTERVIEW AND REVISION QUESTIONS (menu numbers 41-80)
# ======================================================================
def demo_math_module():
    names = [n for n in dir(math) if not n.startswith("_")]
    print(f"math exposes {len(names)} public names, for example: {', '.join(names[:12])} ...")
    print("Constants:", math.pi, math.e, math.tau, math.inf)


def demo_sqrt_vs_power():
    print("math.sqrt(16)  :", math.sqrt(16), "| 16 ** 0.5:", 16 ** 0.5, "| 16 ** 2:", 16 ** 2)
    print("(-4) ** 0.5    :", (-4) ** 0.5, "<- complex result")
    try:
        math.sqrt(-4)
    except ValueError as err:
        print("math.sqrt(-4)  : ValueError -", err)


def demo_pi():
    print("math.pi =", math.pi, "| math.tau =", math.tau, "(2 * pi)")
    print("Circumference / diameter for r = 10:", 2 * math.pi * 10 / 20)


def demo_ceil_floor():
    for x in (2.1, 2.9, -2.1, -2.9):
        print(f"x = {x:>5}: ceil {math.ceil(x):>3}, floor {math.floor(x):>3}")


def demo_trunc():
    for x in (3.7, -3.7):
        print(f"x = {x:>5}: trunc {math.trunc(x):>3}, floor {math.floor(x):>3}, ceil {math.ceil(x):>3}, int() {int(x):>3}")


def demo_pow():
    print("2 ** 100          =", 2 ** 100, "(exact int)")
    print("math.pow(2, 100)  =", math.pow(2, 100), "(float)")
    print("(-8) ** (1/3)     =", (-8) ** (1 / 3), "(complex)")
    for label, call in (("math.pow(-8, 1/3)", lambda: math.pow(-8, 1 / 3)), ("0 ** -1", lambda: 0 ** -1),
                        ("math.pow(0, -1)", lambda: math.pow(0, -1))):
        try:
            call()
        except (ValueError, ZeroDivisionError) as err:
            print(f"{label:<18}= {type(err).__name__}: {err}")


def demo_factorial():
    print("0! =", math.factorial(0), "| 5! =", math.factorial(5))
    print("Choosing 2 of 5 uses 5!/(2! * 3!) =", math.factorial(5) // (math.factorial(2) * math.factorial(3)),
          "= math.comb(5, 2) =", math.comb(5, 2))


def demo_gcd_lcm():
    a, b = 12, 18
    print(f"gcd({a}, {b}) = {math.gcd(a, b)} | lcm({a}, {b}) = {math.lcm(a, b)} | gcd * lcm = {math.gcd(a, b) * math.lcm(a, b)} = a * b = {a * b}")


def demo_fmod():
    for a, b in ((-7, 3), (7, -3)):
        print(f"{a} % {b} = {a % b:>2} | math.fmod({a}, {b}) = {math.fmod(a, b)}")


def demo_nan():
    nan = float("nan")
    print("inf - inf =", float("inf") - float("inf"))
    print("nan == nan:", nan == nan, "| nan != nan:", nan != nan, "| math.isnan(nan):", math.isnan(nan))


def demo_float_equality():
    print("0.1 + 0.2        =", repr(0.1 + 0.2))
    print("0.1 + 0.2 == 0.3 :", 0.1 + 0.2 == 0.3)
    print("isclose          :", math.isclose(0.1 + 0.2, 0.3))


def demo_isclose():
    print("isclose(1.0, 1.0000000001) :", math.isclose(1.0, 1.0000000001), "(default rel_tol=1e-09)")
    print("isclose(1.0, 1.001)        :", math.isclose(1.0, 1.001))
    print("isclose(1.0, 1.001, rel_tol=0.01):", math.isclose(1.0, 1.001, rel_tol=0.01))
    print("isclose(0.0, 1e-12)        :", math.isclose(0.0, 1e-12), "| with abs_tol=1e-9:", math.isclose(0.0, 1e-12, abs_tol=1e-9))


def demo_radians():
    print("sin(90) treated as radians :", math.sin(90))
    print("sin(radians(90))           :", math.sin(math.radians(90)))
    print("degrees(pi) =", math.degrees(math.pi), "| radians(180) =", math.radians(180))


def demo_logs():
    print("math.log(math.e)  =", math.log(math.e), "| math.log(100, 10) =", math.log(100, 10), "| math.log10(100) =", math.log10(100))
    print("math.log(1000, 10) =", math.log(1000, 10), "<- tiny rounding error")
    print("math.log10(1000)   =", math.log10(1000), "<- exact")
    print("math.log2(8) =", math.log2(8))


def demo_hypot():
    print("hypot(3, 4)    =", math.hypot(3, 4))
    print("hypot(1, 2, 2) =", math.hypot(1, 2, 2), "(any number of coordinates)")
    print("hypot(1e200, 1e200) =", math.hypot(1e200, 1e200), "| naive sqrt(x*x + y*y) overflows:",
          end=" ")
    try:
        print(math.sqrt(1e200 ** 2 + 1e200 ** 2))
    except OverflowError:
        print("OverflowError")


def demo_dist_vs_hypot():
    p, q = (1, 2), (4, 6)
    print("dist(p, q)                       =", math.dist(p, q))
    print("hypot(q[0]-p[0], q[1]-p[1])      =", math.hypot(q[0] - p[0], q[1] - p[1]))
    print("hypot(*p) = length of vector p   =", math.hypot(*p), "| dist(p, (0, 0)) =", math.dist(p, (0, 0)))


def demo_statistics_module():
    names = [n for n in statistics.__all__]
    print("Public names:", ", ".join(names))


def demo_descriptive():
    data = [3, 5, 7, 7, 9, 10, 100]
    print("Data:", data)
    print(f"center: mean {statistics.mean(data):.1f}, median {statistics.median(data)}, mode {statistics.mode(data)}")
    print(f"spread: range {max(data) - min(data)}, stdev {statistics.stdev(data):.1f}")


def demo_mean():
    data = [4, 8, 6, 5, 7]
    print(f"sum {sum(data)} / count {len(data)} = {statistics.mean(data)}")


def demo_median():
    print("Odd count  [3, 1, 2]       ->", statistics.median([3, 1, 2]))
    print("Even count [4, 1, 3, 2]    ->", statistics.median([4, 1, 3, 2]), "(average of 2 and 3)")


def demo_mode():
    print("mode([1, 2, 2, 3])   =", statistics.mode([1, 2, 2, 3]))
    print("mode(['a','b','b'])  =", statistics.mode(["a", "b", "b"]), "(works for text too)")
    print("multimode([1, 1, 2, 2]) =", statistics.multimode([1, 1, 2, 2]))
    print("mode([1, 1, 2, 2])      =", statistics.mode([1, 1, 2, 2]), "(first mode found, Python 3.8+)")


def demo_median_low_high():
    data = [1, 3, 5, 7]
    print(f"median {statistics.median(data)} | median_low {statistics.median_low(data)} | median_high {statistics.median_high(data)}")


def demo_outlier():
    data = [10, 12, 11, 13, 12, 95]
    q1_, _, q3_ = statistics.quantiles(data, n=4)
    iqr = q3_ - q1_
    print("Data:", data)
    print("Outliers by the 1.5 x IQR rule:", [x for x in data if x < q1_ - 1.5 * iqr or x > q3_ + 1.5 * iqr])


def demo_outlier_effect():
    data = [10, 12, 11, 13, 12]
    print(f"Without outlier: mean {statistics.mean(data):.2f}, median {statistics.median(data)}")
    data.append(95)
    print(f"With 95 added  : mean {statistics.mean(data):.2f}, median {statistics.median(data)}")


def demo_range():
    data = [4, 9, 2, 15, 7]
    print(f"max {max(data)} - min {min(data)} = range {max(data) - min(data)}  (the statistics module has no range function)")


def demo_variance():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    mean = statistics.mean(data)
    print("mean:", mean, "| squared deviations:", [(x - mean) ** 2 for x in data])
    print("average of squared deviations = pvariance =", statistics.pvariance(data))


def demo_stdev():
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    print("pvariance:", statistics.pvariance(data), "-> square root:", math.sqrt(statistics.pvariance(data)),
          "= pstdev:", statistics.pstdev(data))


def demo_pop_vs_sample():
    data = [72, 85, 90, 66, 78]
    print("population variance:", round(statistics.pvariance(data), 2), "| sample variance:", round(statistics.variance(data), 2))


def demo_bessel():
    rng = random.Random(7)
    n, trials = 5, 5000
    by_n = by_n1 = 0.0
    for _ in range(trials):
        batch = [rng.gauss(50, 10) for _ in range(n)]
        by_n += statistics.pvariance(batch)
        by_n1 += statistics.variance(batch)
    print(f"True variance is 100. Average over {trials:,} samples of size {n}:")
    print(f"  divide by n     : {by_n / trials:.1f} (biased low)")
    print(f"  divide by n - 1 : {by_n1 / trials:.1f} (unbiased)")


def demo_variance_functions():
    data = [4, 8, 6]
    print("variance :", statistics.variance(data), "| pvariance:", round(statistics.pvariance(data), 4))
    try:
        statistics.variance([5])
    except StatisticsError as err:
        print("variance([5]) ->", err)
    print("pvariance([5]) =", statistics.pvariance([5]))


def demo_stdev_functions():
    data = [4, 8, 6]
    print("stdev :", round(statistics.stdev(data), 4), "| pstdev:", round(statistics.pstdev(data), 4))


def demo_covariance():
    x, y = [1, 2, 3, 4, 5], [2, 4, 5, 4, 5]
    print("covariance(x, y)           :", statistics.covariance(x, y))
    print("covariance(x, reversed y)  :", statistics.covariance(x, y[::-1]))
    print("covariance in other units  :", statistics.covariance([v * 100 for v in x], y), "<- changes with units")


def demo_correlation():
    x, y = [1, 2, 3, 4, 5], [2, 4, 5, 4, 5]
    print("correlation:", round(statistics.correlation(x, y), 4))
    print("same value after rescaling x:", round(statistics.correlation([v * 100 for v in x], y), 4), "(unit-free)")


def demo_correlation_range():
    x = [1, 2, 3, 4, 5, 6]
    print("perfect positive :", statistics.correlation(x, [2 * v + 1 for v in x]))
    print("perfect negative :", statistics.correlation(x, [-3 * v for v in x]))
    print("almost no link   :", round(statistics.correlation(x, [5, 1, 4, 2, 6, 3]), 3))


def demo_correlation_causation():
    rng = random.Random(3)
    temperature = [rng.uniform(15, 38) for _ in range(60)]
    ice_cream = [4 * t + rng.gauss(0, 8) for t in temperature]
    swimming_accidents = [0.2 * t + rng.gauss(0, 1.5) for t in temperature]
    print("Both series are driven by temperature, not by each other.")
    print(f"correlation(ice cream sales, swimming accidents) = {statistics.correlation(ice_cream, swimming_accidents):.2f}")
    print("Buying ice cream does not cause accidents: temperature is a confounder.")


def demo_linear_regression():
    result = statistics.linear_regression([1, 2, 3, 4], [3, 5, 7, 9])
    print("Result:", result)
    print("Type  :", type(result).__name__, "| slope =", result.slope, "| intercept =", result.intercept)
    slope, intercept = result
    print("Unpacks like a tuple:", slope, intercept)


def demo_means_compare():
    data = [1, 2, 4, 8, 16]
    print(f"arithmetic {statistics.mean(data):.3f} | geometric {statistics.geometric_mean(data):.3f} | harmonic {statistics.harmonic_mean(data):.3f}")
    print("Growth +100%, -50%: arithmetic of factors", statistics.mean([2, 0.5]),
          "(suggests growth) vs geometric", statistics.geometric_mean([2, 0.5]), "(true: no net change)")


def demo_harmonic():
    print("Average speed over equal distances at 30 and 60 km/h:", statistics.harmonic_mean([30, 60]), "km/h")
    print("Price/earnings ratios 10 and 20 averaged properly   :", round(statistics.harmonic_mean([10, 20]), 2))


def demo_quartiles():
    data = [1, 3, 5, 7, 9, 11, 13, 15]
    q1_, q2_, q3_ = statistics.quantiles(data, n=4)
    print("Data:", data)
    print(f"Q1 {q1_} | Q2 {q2_} | Q3 {q3_} | IQR {q3_ - q1_}")


def demo_normal_cdf():
    dist = NormalDist(100, 15)
    print("cdf(100) =", dist.cdf(100), "(half the values are below the mean)")
    print("cdf(115) =", round(dist.cdf(115), 4), "| P(X > 115) =", round(1 - dist.cdf(115), 4))


INTERVIEW = [
    ("What is the purpose of Python's math module?",
     ["It provides mathematical functions and constants for real (float) numbers, implemented on top of the C maths library: square roots, powers, logarithms, trigonometry, rounding functions, factorials, GCD/LCM, distances and constants such as pi and e.",
      "For complex numbers use cmath; for fast array maths use NumPy."], demo_math_module),
    ("What is the difference between math.sqrt() and the exponent operator?",
     ["math.sqrt(x) always returns a float and raises ValueError for negative input. x ** 0.5 also gives a float, but a negative base produces a complex number instead of an error. The ** operator is more general (any exponent, and exact integer results for integer powers such as 16 ** 2)."], demo_sqrt_vs_power),
    ("What does math.pi represent?",
     ["The ratio of a circle's circumference to its diameter, about 3.14159. It is a float approximation of an irrational number. math.tau is 2 * pi, the ratio of circumference to radius."], demo_pi),
    ("What is the difference between ceil() and floor()?",
     ["ceil() rounds up toward positive infinity and floor() rounds down toward negative infinity. They agree only for whole numbers. For negative numbers the results can surprise: ceil(-2.1) is -2 and floor(-2.1) is -3."], demo_ceil_floor),
    ("How does math.trunc() behave with negative numbers?",
     ["trunc() simply drops the fractional part, which means it rounds toward zero. For negative numbers it therefore behaves like ceil (trunc(-3.7) is -3), unlike floor, which gives -4."], demo_trunc),
    ("What is the difference between math.pow() and the ** operator?",
     ["math.pow() always converts its arguments to floats and returns a float, following the C library: invalid cases raise ValueError. The ** operator keeps integers exact (2 ** 100 is an exact big integer), returns a complex number for a negative base with a fractional exponent, and raises ZeroDivisionError for 0 ** -1."], demo_pow),
    ("What is factorial, and what is the value of 0!?",
     ["n! is the product of all whole numbers from 1 to n. By definition 0! = 1: it is the empty product, and it keeps formulas such as combinations (n! / (k! * (n - k)!)) valid when k = 0 or k = n. math.factorial() accepts only non-negative integers."], demo_factorial),
    ("What is the difference between GCD and LCM?",
     ["The GCD (greatest common divisor) is the largest integer that divides all the numbers. The LCM (least common multiple) is the smallest positive integer that all the numbers divide. For two numbers, gcd(a, b) * lcm(a, b) = |a * b|."], demo_gcd_lcm),
    ("What is the difference between math.fmod() and %?",
     ["Both give a remainder, but the sign differs. The % operator takes the sign of the divisor (floored division), while math.fmod() follows the C convention and takes the sign of the dividend. fmod() always returns a float and is often preferred for floating-point numbers."], demo_fmod),
    ("What is NaN, and how can it be checked in Python?",
     ["NaN means 'Not a Number', the float result of undefined operations such as inf - inf or float('nan'). It is never equal to anything, including itself, so use math.isnan(x) (or x != x) instead of x == nan."], demo_nan),
    ("Why should floating-point values not always be compared using ==?",
     ["Floats are stored in binary, and many decimal fractions (0.1, 0.2) cannot be represented exactly, so tiny rounding errors appear and results that should match differ slightly. Compare with a tolerance (math.isclose) or use decimal.Decimal for exact decimal arithmetic."], demo_float_equality),
    ("What is the purpose of math.isclose()?",
     ["It tests whether two numbers are 'close enough' using a relative tolerance (rel_tol, default 1e-09) and an optional absolute tolerance (abs_tol, default 0.0). Set abs_tol when comparing against zero, because a relative test never succeeds there."], demo_isclose),
    ("Why do Python's trigonometric functions use radians?",
     ["Radians are the natural angle unit: an angle is the arc length divided by the radius, which makes calculus formulas and series expansions simple. The C library, and so Python, uses radians. Convert with math.radians() and math.degrees()."], demo_radians),
    ("What is the difference between math.log() and math.log10()?",
     ["math.log(x) is the natural logarithm (base e) unless you pass a base as a second argument. math.log10(x) is the base-10 logarithm and is more accurate for powers of ten, while math.log2() is the base-2 version."], demo_logs),
    ("What is the purpose of math.hypot()?",
     ["It returns the Euclidean norm sqrt(x1^2 + x2^2 + ...), for example the hypotenuse of a right triangle. It is more accurate than writing the formula by hand and avoids intermediate overflow or underflow. Since Python 3.8 it accepts any number of coordinates."], demo_hypot),
    ("What is the difference between math.dist() and math.hypot()?",
     ["math.dist(p, q) measures the distance between two points given as sequences. math.hypot(*coords) gives the length of one vector from the origin. dist(p, q) equals hypot of the coordinate differences, and hypot(*p) equals dist(p, origin)."], demo_dist_vs_hypot),
    ("What is the purpose of the statistics module?",
     ["It offers basic descriptive statistics for real-valued data in the standard library: averages (mean, median, mode), spread (variance, standard deviation, quantiles), correlation and regression, and NormalDist. It suits small datasets; use NumPy, pandas or SciPy for large data or advanced methods."], demo_statistics_module),
    ("What is descriptive statistics?",
     ["Descriptive statistics summarizes the data you have, with measures of centre (mean, median, mode), spread (range, variance, standard deviation, quartiles) and shape, without drawing conclusions beyond that data. Inferential statistics goes further and uses a sample to make claims about a population."], demo_descriptive),
    ("What is the mean?",
     ["The arithmetic mean is the sum of the values divided by how many there are. It uses every value, so it is sensitive to outliers."], demo_mean),
    ("What is the median?",
     ["The middle value of the sorted data; with an even number of values it is the average of the two middle ones. It is resistant to outliers."], demo_median),
    ("What is the mode?",
     ["The most frequent value. It works for text and categories as well as numbers. A dataset can have several modes, so statistics.multimode() returns them all, while statistics.mode() returns the first one found."], demo_mode),
    ("What is the difference between median_low() and median_high()?",
     ["With an odd number of values they equal the median. With an even number, median_low() returns the smaller of the two middle values and median_high() the larger, instead of averaging them. Both always return actual data points, which is useful for discrete data."], demo_median_low_high),
    ("What is an outlier?",
     ["A value that lies unusually far from the rest of the data. It may be a measurement or entry error, or a genuine rare event. A common rule flags values more than 1.5 * IQR below Q1 or above Q3."], demo_outlier),
    ("How can an outlier affect the mean and median?",
     ["The mean can move a lot, because every value contributes to it. The median is resistant and usually changes only slightly, since it depends on the middle position. A large gap between mean and median hints at outliers or skew."], demo_outlier_effect),
    ("What is range?",
     ["The difference between the largest and smallest values. It is simple but very sensitive to outliers and ignores everything between the extremes. The statistics module has no range function; use max(data) - min(data)."], demo_range),
    ("What is variance?",
     ["The average of the squared deviations from the mean. It measures how spread out the data is, and its units are the square of the data's units."], demo_variance),
    ("What is standard deviation?",
     ["The square root of the variance. It measures spread in the same units as the data, so it is easier to interpret: a typical value lies roughly one standard deviation from the mean."], demo_stdev),
    ("What is the difference between population variance and sample variance?",
     ["Population variance divides the sum of squared deviations by N and applies when the data is the whole population. Sample variance divides by n - 1 and is used when the data is a sample, to estimate the population variance."], demo_pop_vs_sample),
    ("Why does sample variance use n - 1?",
     ["Deviations are measured from the sample mean, which sits closer to the data than the true mean does, so dividing by n underestimates the true variance. Dividing by n - 1 (Bessel's correction, reflecting n - 1 degrees of freedom) makes the estimate unbiased on average."], demo_bessel),
    ("What is the difference between variance() and pvariance()?",
     ["variance() computes the sample variance (divides by n - 1) and needs at least two data points. pvariance() computes the population variance (divides by n) and works with a single point."], demo_variance_functions),
    ("What is the difference between stdev() and pstdev()?",
     ["The same distinction: stdev() is the sample standard deviation (n - 1) and pstdev() is the population standard deviation (n). Each is the square root of its matching variance function."], demo_stdev_functions),
    ("What is covariance?",
     ["A measure of how two variables vary together. It is positive when they tend to be above or below their means at the same time, negative when one is high while the other is low, and near zero when there is no linear relationship. Its size depends on the units, so it is hard to compare. statistics.covariance() gives the sample covariance."], demo_covariance),
    ("What is correlation?",
     ["The standardized version of covariance: Pearson's r = covariance / (std dev of x * std dev of y). It has no units and measures the strength and direction of a linear relationship. statistics.correlation() computes it."], demo_correlation),
    ("What is the range of Pearson's correlation coefficient?",
     ["From -1 to +1. +1 is a perfect positive linear relationship, -1 a perfect negative one, and values near 0 mean little or no linear relationship (there may still be a non-linear one)."], demo_correlation_range),
    ("Does correlation imply causation? Explain.",
     ["No. Two variables can correlate because of a hidden common cause (a confounder), because the causation runs the other way, or by coincidence. Establishing causation needs a controlled experiment or careful causal analysis."], demo_correlation_causation),
    ("What does statistics.linear_regression() return?",
     ["A named tuple, LinearRegression(slope, intercept), describing the least-squares line y = slope * x + intercept. It needs Python 3.10+; Python 3.11 added a proportional option that forces the line through the origin."], demo_linear_regression),
    ("What is the difference between arithmetic mean and geometric mean?",
     ["The arithmetic mean adds the values and divides by n. The geometric mean multiplies them and takes the n-th root, so it suits growth rates and ratios. For positive data the geometric mean is never larger than the arithmetic mean."], demo_means_compare),
    ("When is harmonic mean useful?",
     ["For averaging rates or ratios over a fixed quantity, such as average speed over equal distances, or price-to-earnings ratios. It gives more weight to the smaller values."], demo_harmonic),
    ("What are quartiles?",
     ["Three cut points that split sorted data into four groups with equal numbers of values: Q1 (25th percentile), Q2 (the median) and Q3 (75th percentile). The interquartile range IQR = Q3 - Q1 measures the spread of the middle half. Use statistics.quantiles(data, n=4)."], demo_quartiles),
    ("What does NormalDist.cdf() calculate?",
     ["The cumulative distribution function: the probability that a normally distributed value is less than or equal to x, P(X <= x). Its inverse is NormalDist.inv_cdf(p)."], demo_normal_cdf),
]


def show_interview_answer(index, with_demo=True):
    """Print interview question `index` (1-based) with its answer and optional demo."""
    text, paragraphs, demo = INTERVIEW[index - 1]
    print(f"Interview Q{index}: {text}\n")
    for paragraph in paragraphs:
        print(textwrap.fill(paragraph, width=84, initial_indent="  ", subsequent_indent="  "))
    if with_demo and demo is not None:
        print("\nLive example:")
        try:
            demo()
        except AttributeError:
            print("  (this example needs Python 3.10 or newer)")


def make_interview_runner(index):
    return lambda: show_interview_answer(index)


for _index, _entry in enumerate(INTERVIEW, start=1):
    QUESTIONS[40 + _index] = (_entry[0], make_interview_runner(_index))


def revision_mode():
    """Print all 40 answers (without live examples) for quick revision."""
    for index in range(1, len(INTERVIEW) + 1):
        show_interview_answer(index, with_demo=False)
        print("-" * 70)


# ======================================================================
#  MENU
# ======================================================================
def show_menu():
    print("\n" + "=" * 70)
    print("        Python math & statistics - practice and revision")
    print("=" * 70)
    for section_name, start, end in SECTIONS:
        print(f"\n{section_name}")
        print("-" * min(len(section_name), 68))
        for number in range(start, end + 1):
            title = QUESTIONS[number][0]
            print(f"  {number:>2}. {title if len(title) <= 62 else title[:59] + '...'}")
    print("\n  r = print every interview answer for revision")


def main():
    show_menu()
    while True:
        choice = input("\nNumber (m = menu, r = revision, 0 = exit): ").strip().lower()
        if choice == "0":
            print("Goodbye!")
            break
        if choice == "m":
            show_menu()
            continue
        if choice == "r":
            revision_mode()
            continue
        if not choice.isdigit() or int(choice) not in QUESTIONS:
            print("Please enter a number from 1 to 80.")
            continue
        number = int(choice)
        title, func = QUESTIONS[number]
        print(f"\n--- {number}: {title} ---\n" if number <= 40 else "")
        try:
            func()
        except (KeyboardInterrupt, EOFError):
            print("\n(Cancelled.)")


if __name__ == "__main__":
    main()