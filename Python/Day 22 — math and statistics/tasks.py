"""
math_statistics_projects.py
---------------------------
Ten mini projects using the math and statistics modules.

   1. Mathematical calculator          6. Outlier and median comparison
   2. Geometry calculator              7. Study hours and marks analysis
   3. GCD and LCM calculator           8. Distance calculator (2D / 3D)
   4. Student marks statistics         9. Number properties analyzer
   5. Population vs sample analysis   10. Normal distribution explorer
"""

import math
import random
import statistics
import sys
from functools import reduce
from statistics import NormalDist, StatisticsError

# ======================================================================
#  Registry: the @question decorator stores each task in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("Mini Projects", 1, 10),
]


def question(number, title):
    """Register a function as task `number` with a menu `title`."""
    def register(func):
        QUESTIONS[number] = (title, func)
        return func
    return register


# ======================================================================
#  INPUT AND FORMATTING HELPERS
# ======================================================================
def fmt(value, digits=10):
    """Show whole numbers without '.0' and long decimals with `digits` significant digits."""
    if isinstance(value, int):
        return str(value)
    if math.isfinite(value) and value == int(value) and abs(value) < 1e15:
        return str(int(value))
    return f"{value:.{digits}g}"


def ask_float(prompt, low=None, high=None, low_exclusive=False, high_exclusive=False, default=None):
    """Ask until a finite number inside the allowed range is typed (Enter = default)."""
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            number = float(text)
        except ValueError:
            print(f"  '{text}' is not a number.")
            continue
        if not math.isfinite(number):
            print("  Please enter a finite number.")
        elif low is not None and (number <= low if low_exclusive else number < low):
            print(f"  The value must be {'greater than' if low_exclusive else 'at least'} {fmt(low)}.")
        elif high is not None and (number >= high if high_exclusive else number > high):
            print(f"  The value must be {'less than' if high_exclusive else 'at most'} {fmt(high)}.")
        else:
            return number


def ask_int(prompt, low=None, high=None, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            number = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if low is not None and number < low:
            print(f"  The number must be at least {low}.")
        elif high is not None and number > high:
            print(f"  The number must be at most {high}.")
        else:
            return number


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def parse_numbers(text, cast=float):
    """Split on commas/spaces and convert. Returns (values, list_of_bad_tokens)."""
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


# ======================================================================
#  TASK 1 - MATHEMATICAL CALCULATOR
# ======================================================================
def safe_divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def safe_power(a, b):
    try:
        return math.pow(a, b)
    except OverflowError:
        raise OverflowError("The result is too large to represent") from None
    except ValueError:
        raise ValueError("Not defined for real numbers (for example 0 to a negative power, "
                         "or a negative base with a fractional exponent)") from None


def safe_sqrt(x):
    if x < 0:
        raise ValueError("Square root needs a non-negative number")
    return math.sqrt(x)


BINARY_OPERATIONS = {
    "1": ("Addition (a + b)", lambda a, b: a + b),
    "2": ("Subtraction (a - b)", lambda a, b: a - b),
    "3": ("Multiplication (a * b)", lambda a, b: a * b),
    "4": ("Division (a / b)", safe_divide),
    "5": ("Exponentiation (a ** b)", safe_power),
}
UNARY_OPERATIONS = {
    "6": ("Square root (of a and b)", "sqrt", safe_sqrt),
    "7": ("Floor (of a and b)", "floor", math.floor),
    "8": ("Ceiling (of a and b)", "ceil", math.ceil),
    "9": ("Absolute value (of a and b)", "|x|", math.fabs),
}


@question(1, "Mathematical calculator")
def task1():
    a = ask_float("First number : ")
    b = ask_float("Second number: ")
    while True:
        print(f"\nNumbers: a = {fmt(a)}, b = {fmt(b)}")
        for key, (label, _) in BINARY_OPERATIONS.items():
            print(f"  {key}. {label}")
        for key, (label, _, _) in UNARY_OPERATIONS.items():
            print(f"  {key}. {label}")
        print("  n. Enter new numbers      0. Back")
        choice = input("Choice: ").strip().lower()
        if choice == "0":
            break
        if choice == "n":
            a = ask_float("First number : ")
            b = ask_float("Second number: ")
        elif choice in BINARY_OPERATIONS:
            label, function = BINARY_OPERATIONS[choice]
            try:
                print(f"  {label.split(' (')[0]}: {fmt(function(a, b))}")
            except (ZeroDivisionError, ValueError, OverflowError) as err:
                print("  Error:", err)
        elif choice in UNARY_OPERATIONS:
            label, symbol, function = UNARY_OPERATIONS[choice]
            for name, value in (("a", a), ("b", b)):
                try:
                    print(f"  {symbol}({name} = {fmt(value)}) = {fmt(function(value))}")
                except (ValueError, OverflowError) as err:
                    print(f"  {symbol}({name} = {fmt(value)}): Error - {err}")
        else:
            print("  Invalid choice.")


# ======================================================================
#  TASK 2 - GEOMETRY CALCULATOR
# ======================================================================
def ask_dimension(prompt):
    """A dimension must be a positive number."""
    return ask_float(prompt, low=0, low_exclusive=True)


@question(2, "Geometry calculator")
def task2():
    while True:
        print("\n1. Circle (area, circumference)")
        print("2. Rectangle (area, perimeter)")
        print("3. Triangle (area from base and height)")
        print("4. Right triangle (hypotenuse)")
        print("0. Back")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice == "1":
            radius = ask_dimension("Radius: ")
            print(f"  Area          = pi * r^2 = {math.pi * radius ** 2:.4f}")
            print(f"  Circumference = 2 * pi * r = {2 * math.pi * radius:.4f}")
        elif choice == "2":
            length = ask_dimension("Length: ")
            width = ask_dimension("Width : ")
            print(f"  Area      = {fmt(length * width)}")
            print(f"  Perimeter = {fmt(2 * (length + width))}")
        elif choice == "3":
            base = ask_dimension("Base  : ")
            height = ask_dimension("Height: ")
            print(f"  Area = 1/2 * base * height = {fmt(0.5 * base * height)}")
        elif choice == "4":
            a = ask_dimension("Side a: ")
            b = ask_dimension("Side b: ")
            print(f"  Hypotenuse = hypot(a, b) = {math.hypot(a, b):.4f}")
        else:
            print("  Invalid choice.")


# ======================================================================
#  TASK 3 - GCD AND LCM CALCULATOR
# ======================================================================
def gcd_loop(a, b):
    """Euclid's algorithm written with a loop."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def gcd_of_list(numbers):
    return reduce(gcd_loop, numbers, 0)


def lcm_of_list(numbers):
    result = 1
    for number in numbers:
        if number == 0:
            return 0
        result = abs(result * number) // gcd_loop(result, number)
    return result


@question(3, "GCD and LCM calculator")
def task3():
    while True:
        text = input("Enter two or more integers (space or comma separated): ")
        numbers, bad = parse_numbers(text, cast=int)
        if bad:
            print("  Not whole numbers:", ", ".join(bad))
        elif len(numbers) < 2:
            print("  Please enter at least two integers.")
        else:
            break
    print("\nNumbers:", numbers)
    print("GCD (math.gcd):", math.gcd(*numbers))
    print("LCM (math.lcm):", math.lcm(*numbers))
    own_gcd, own_lcm = gcd_of_list(numbers), lcm_of_list(numbers)
    print("\nOwn loop version:")
    print("GCD (Euclid loop):", own_gcd)
    print("LCM (from the GCD):", own_lcm)
    print("Both methods agree:", own_gcd == math.gcd(*numbers) and own_lcm == math.lcm(*numbers))


# ======================================================================
#  TASK 4 - STUDENT MARKS STATISTICS
# ======================================================================
def read_marks():
    """Ask for marks between 0 and 100. Returns [] if the user enters nothing."""
    while True:
        text = input("Enter marks (0-100) separated by spaces or commas (blank = none): ").strip()
        if not text:
            return []
        marks, bad = parse_numbers(text)
        out_of_range = [m for m in marks if not 0 <= m <= 100]
        if bad:
            print("  Not numbers:", ", ".join(bad))
        elif out_of_range:
            print("  Marks must be between 0 and 100. Problem values:", ", ".join(fmt(m) for m in out_of_range))
        else:
            return marks


@question(4, "Student marks statistics")
def task4():
    marks = read_marks()
    try:
        mean = statistics.mean(marks)                  # raises StatisticsError for an empty list
    except StatisticsError:
        print("No marks were entered, so there is nothing to calculate.")
        return
    modes = statistics.multimode(marks)
    print(f"\nStudents      : {len(marks)}")
    print(f"Mean          : {mean:.2f}")
    print(f"Median        : {fmt(statistics.median(marks))}")
    if len(modes) == len(set(marks)) and len(marks) > 1:
        print("Mode(s)       : none - every value appears once")
    else:
        print("Mode(s)       :", ", ".join(fmt(m) for m in modes))
    print(f"Minimum       : {fmt(min(marks))}")
    print(f"Maximum       : {fmt(max(marks))}")
    print(f"Range         : {fmt(max(marks) - min(marks))}")
    print(f"Pop. variance : {statistics.pvariance(marks):.2f}")
    print(f"Pop. std dev  : {statistics.pstdev(marks):.2f}")


# ======================================================================
#  TASK 5 - POPULATION VS SAMPLE ANALYSIS
# ======================================================================
def print_spread(name, data):
    print(f"{name}: {data}")
    print(f"  Population variance : {statistics.pvariance(data):8.3f}   (divides by n = {len(data)})")
    print(f"  Sample variance     : {statistics.variance(data):8.3f}   (divides by n - 1 = {len(data) - 1})")
    print(f"  Population std dev  : {statistics.pstdev(data):8.3f}")
    print(f"  Sample std dev      : {statistics.stdev(data):8.3f}")


@question(5, "Population vs sample analysis")
def task5():
    whole_class = [72, 85, 90, 66, 78, 88, 95, 70]            # every student in the class
    sample_of_year = [64, 82, 91, 70, 77]                      # 5 students picked from a year of 200
    print_spread("Dataset A - the WHOLE class (a population)", whole_class)
    print()
    print_spread("Dataset B - 5 students from a year group (a sample)", sample_of_year)

    if ask_yes_no("\nAnalyse your own numbers too? (y/n): "):
        while True:
            values, bad = parse_numbers(input("Enter at least two numbers: "))
            if bad or len(values) < 2:
                print("  Need two or more valid numbers.")
                continue
            print_spread("Your data", values)
            break

    print("\nWhy the values differ")
    print("  Population formulas assume you have EVERY value, so the data's own mean is the true")
    print("  mean and dividing by n is correct.")
    print("  A sample's mean is itself estimated from the same data, so the points sit closer to")
    print("  it than to the true mean, and dividing by n would underestimate the spread.")
    print("  Dividing by n - 1 (Bessel's correction) compensates. The effect fades as n grows.")

    rng = random.Random(7)
    n, trials, true_variance = 5, 5000, 100                    # normal data with sigma = 10
    divide_by_n = divide_by_n_minus_1 = 0.0
    for _ in range(trials):
        batch = [rng.gauss(50, 10) for _ in range(n)]
        divide_by_n += statistics.pvariance(batch)
        divide_by_n_minus_1 += statistics.variance(batch)
    print(f"\nSimulation: {trials:,} random samples of size {n} from a distribution whose true variance is {true_variance}")
    print(f"  average of divide-by-n estimates     : {divide_by_n / trials:6.1f}  (too low)")
    print(f"  average of divide-by-(n-1) estimates : {divide_by_n_minus_1 / trials:6.1f}  (close to {true_variance})")


# ======================================================================
#  TASK 6 - OUTLIER AND MEDIAN COMPARISON
# ======================================================================
@question(6, "Outlier and median comparison")
def task6():
    default = [52, 55, 58, 60, 61, 63, 65]
    while True:
        text = input(f"Enter numbers (Enter = {default}): ").strip()
        if not text:
            values = default[:]
            break
        values, bad = parse_numbers(text)
        if bad or not values:
            print("  Please enter valid numbers only.")
            continue
        break
    outlier = ask_float(f"Unusually large value to add (Enter = {fmt(max(values) * 10)}): ",
                        default=max(values) * 10)
    mean_before, median_before = statistics.mean(values), statistics.median(values)
    with_outlier = values + [outlier]
    mean_after, median_after = statistics.mean(with_outlier), statistics.median(with_outlier)

    print(f"\n{'':<10}{'Before':>12}{'After':>12}{'Change':>12}{'% change':>11}")
    for label, before, after in (("Mean", mean_before, mean_after), ("Median", median_before, median_after)):
        change = after - before
        percent = f"{change / before:+.1%}" if before else "n/a"
        print(f"{label:<10}{before:>12.2f}{after:>12.2f}{change:>+12.2f}{percent:>11}")
    print("\nThe mean uses every value, so one extreme value drags it along. The median only")
    print("depends on the middle of the sorted data, so it barely moves: it is 'robust'.")


# ======================================================================
#  TASK 7 - STUDY HOURS AND MARKS ANALYSIS
# ======================================================================
@question(7, "Study hours and marks analysis")
def task7():
    if not hasattr(statistics, "linear_regression"):
        print("This task needs Python 3.10 or newer (statistics.linear_regression).")
        return
    sample_hours = [1, 2, 3, 4, 5, 6, 7, 8]
    sample_marks = [48, 52, 58, 61, 67, 70, 78, 82]
    text = input("Study hours (space/comma separated, Enter = sample data): ").strip()
    if not text:
        hours, marks = sample_hours, sample_marks
    else:
        hours, bad_hours = parse_numbers(text)
        marks, bad_marks = parse_numbers(input("Marks, in the same order: "))
        if bad_hours or bad_marks:
            print("Some values were not numbers.")
            return
        if len(hours) != len(marks) or len(hours) < 3:
            print("Enter the same number of hours and marks (at least 3 pairs).")
            return
    print(f"\nHours: {hours}\nMarks: {marks}")
    try:
        covariance = statistics.covariance(hours, marks)
        correlation = statistics.correlation(hours, marks)
        slope, intercept = statistics.linear_regression(hours, marks)
    except StatisticsError as err:
        print("Cannot analyse this data:", err, "(the values of one list may all be equal)")
        return
    print(f"\nCovariance (sample)     : {covariance:.3f}")
    print(f"Correlation (Pearson r) : {correlation:.4f}   (r squared = {correlation ** 2:.3f})")
    print(f"Regression line         : marks = {slope:.3f} * hours + {intercept:.3f}")
    print(f"  -> each extra hour goes with about {slope:.2f} more marks")

    study = ask_float("\nPredict marks for how many study hours? (Enter = 5.5): ", low=0, default=5.5)
    predicted = slope * study + intercept
    print(f"Predicted marks for {fmt(study)} hours: {predicted:.1f}")
    if not min(hours) <= study <= max(hours):
        print(f"  Warning: {fmt(study)} is outside the observed range {fmt(min(hours))}-{fmt(max(hours))}; "
              "this is extrapolation and may be unreliable.")
    if predicted > 100:
        print("  Marks cannot exceed 100, so the straight-line model breaks down here.")

    print("\nCorrelation is not causation")
    print("  A strong correlation only says two things move together. Study hours may raise marks,")
    print("  but a hidden third factor (motivation, prior knowledge, sleep) could drive both, or")
    print("  students who already do well may simply choose to study more. Proving cause needs a")
    print("  controlled experiment, not just a correlation coefficient.")


# ======================================================================
#  TASK 8 - DISTANCE CALCULATOR
# ======================================================================
def ask_point(label, dimensions):
    names = "x y" if dimensions == 2 else "x y z"
    while True:
        values, bad = parse_numbers(input(f"{label} ({names}): "))
        if bad or len(values) != dimensions:
            print(f"  Please enter exactly {dimensions} numbers.")
            continue
        return tuple(values)


@question(8, "Distance calculator (2D and 3D)")
def task8():
    while True:
        dimensions = ask_int("Dimensions (2 or 3, Enter = 2): ", low=2, high=3, default=2)
        first = ask_point("Point 1", dimensions)
        second = ask_point("Point 2", dimensions)
        distance = math.dist(first, second)
        by_hand = math.sqrt(sum((a - b) ** 2 for a, b in zip(first, second)))
        print(f"\nPoint 1: {first}\nPoint 2: {second}")
        print(f"Euclidean distance (math.dist): {distance:.4f}")
        print(f"Same result from the formula  : {by_hand:.4f}")
        if not ask_yes_no("Another pair? (y/n): "):
            break


# ======================================================================
#  TASK 9 - NUMBER PROPERTIES ANALYZER
# ======================================================================
@question(9, "Number properties analyzer")
def task9():
    n = ask_int("Enter an integer: ")
    print(f"\nProperties of {n}")
    print("-" * 28)
    if n >= 0:
        if n <= 20:
            print(f"Factorial     : {math.factorial(n):,}")
        elif n <= 5000:
            digits = len(str(math.factorial(n)))
            print(f"Factorial     : a number with {digits:,} digits")
        else:
            print("Factorial     : skipped (too large to compute quickly)")
        root = math.sqrt(n)
        exact = math.isqrt(n) ** 2 == n
        print(f"Square root   : {root:.6f}{'  (a perfect square)' if exact else ''}")
    else:
        print("Factorial     : not defined for negative numbers")
        print("Square root   : not defined for negative numbers (in real numbers)")
    print(f"Even or odd   : {'even' if n % 2 == 0 else 'odd'}")
    print(f"Absolute value: {fmt(math.fabs(n))}")
    if n > 0:
        print(f"Logarithms    : ln = {math.log(n):.6f} | log10 = {math.log10(n):.6f} | log2 = {math.log2(n):.6f}")
    else:
        print("Logarithm     : only defined for positive numbers")


# ======================================================================
#  TASK 10 - NORMAL DISTRIBUTION EXPLORER
# ======================================================================
@question(10, "Normal distribution explorer")
def task10():
    mu = ask_float("Mean (Enter = 50): ", default=50.0)
    sigma = ask_float("Standard deviation, > 0 (Enter = 10): ", low=0, low_exclusive=True, default=10.0)
    dist = NormalDist(mu, sigma)
    print(f"\nNormal distribution N(mean = {fmt(mu)}, sd = {fmt(sigma)})")
    print(f"  Mean     : {fmt(dist.mean)}")
    print(f"  Variance : {fmt(dist.variance)}")
    print(f"  Std dev  : {fmt(dist.stdev)}")

    x = ask_float(f"\nFind P(X <= x). Enter x (Enter = {fmt(mu)}): ", default=mu)
    probability = dist.cdf(x)
    print(f"  Cumulative probability at {fmt(x)}: {probability:.4f} ({probability:.2%})")
    print(f"  z-score: {(x - mu) / sigma:+.2f} standard deviations from the mean")

    p = ask_float("\nEnter a cumulative probability strictly between 0 and 1 (Enter = 0.95): ",
                  low=0, high=1, low_exclusive=True, high_exclusive=True, default=0.95)
    print(f"  {p:.2%} of values lie below {dist.inv_cdf(p):.3f}")

    print("\nEmpirical rule check")
    for k in (1, 2, 3):
        inside = dist.cdf(mu + k * sigma)