# Day 20 — `datetime` and `time`

## 1. Introduction

Programs often need to work with dates, times, durations, and timestamps. Examples include:

- Recording when a transaction happened.
- Displaying the current date and time.
- Calculating a person's age.
- Finding the number of days between two dates.
- Measuring how long a program takes to execute.
- Pausing a program for a short period.
- Formatting dates for reports and files.

Python provides two important standard-library modules:

```python
import datetime
import time
```

The `datetime` module provides classes for representing and calculating dates, times, and durations. The `time` module provides functions for working with timestamps, clock time, and delays.

A useful distinction:

| Module | Main focus |
|---|---|
| `datetime` | Representing, formatting, parsing, and calculating dates and times |
| `time` | Timestamps, clock measurements, sleeping, and low-level time functions |

## 2. Date and time concepts

Before using the modules, understand these terms:

- **Date:** Calendar day, month, and year.
- **Time:** Hour, minute, second, and possibly microsecond.
- **Datetime:** A date combined with a time.
- **Duration:** An amount of elapsed time.
- **Timestamp:** A numeric representation of a point in time, commonly seconds since the Unix epoch.
- **Time zone:** A region's rules for its local time and offset from UTC.
- **UTC:** Coordinated Universal Time, a global time standard.

### 2.1 Unix epoch

Many computer systems represent time as the number of seconds since the Unix epoch:

**1970-01-01 00:00:00 UTC**

For example, a timestamp may look like this:

```python
import time

print(time.time())
```

The returned value is usually a floating-point number representing seconds since the epoch. It is not a formatted calendar date.

### 2.2 Naive and aware datetimes

A **naive datetime** does not contain enough time-zone information to identify an unambiguous moment globally.

```python
from datetime import datetime

now = datetime.now()
print(now)
print(now.tzinfo)  # Usually None
```

An **aware datetime** has time-zone information.

```python
from datetime import datetime, timezone

utc_now = datetime.now(timezone.utc)
print(utc_now)
print(utc_now.tzinfo)
```

Use aware datetimes when representing real-world moments across time zones, especially for applications involving users in different locations.

## 3. The `datetime` module

Import the module:

```python
import datetime
```

Or import the classes directly:

```python
from datetime import date, time, datetime, timedelta, timezone
```

The most important classes are:

| Class | Purpose |
|---|---|
| `date` | Represents a calendar date |
| `time` | Represents a time of day |
| `datetime` | Represents a date and time together |
| `timedelta` | Represents a duration or difference between dates/times |
| `timezone` | Represents a fixed UTC offset |

Be careful with naming: `datetime.time` is a class for time-of-day values, while the separate standard-library `time` module provides functions such as `sleep()` and `time()`.

## 4. The `date` class

A `date` object represents a calendar date without a time of day.

### 4.1 Creating a date

```python
from datetime import date

specific_date = date(2026, 12, 7)

print(specific_date)
print(type(specific_date))
```

Constructor:

```python
date(year, month, day)
```

The year, month, and day must form a valid calendar date. Invalid values raise `ValueError`.

### 4.2 Get today's date: `date.today()`

```python
from datetime import date

today = date.today()
print(today)
```

Returns a `date` object based on the system's local date.

### 4.3 Access date attributes

```python
from datetime import date

today = date.today()

print(today.year)
print(today.month)
print(today.day)
print(today.weekday())
print(today.isoweekday())
```

| Attribute / method | Meaning |
|---|---|
| `.year` | Year |
| `.month` | Month number from 1 to 12 |
| `.day` | Day of month |
| `.weekday()` | Monday = 0 through Sunday = 6 |
| `.isoweekday()` | Monday = 1 through Sunday = 7 |
| `.isocalendar()` | ISO year, week number, and weekday |

Example:

```python
from datetime import date

today = date.today()

if today.weekday() == 6:
    print("It is Sunday")
```

### 4.4 Replace part of a date: `date.replace()`

Returns a new date with selected components changed.

```python
from datetime import date

original = date(2026, 12, 7)
updated = original.replace(year=2027)

print(original)
print(updated)
```

The original object is unchanged because date objects are immutable.

### 4.5 Format a date: `date.strftime()`

Converts a date into a formatted string.

```python
from datetime import date

today = date.today()

print(today.strftime("%d-%m-%Y"))
print(today.strftime("%B %d, %Y"))
print(today.strftime("%A"))
```

`strftime(format)` returns a string. The format codes are explained later.

## 5. The `time` class from `datetime`

The `datetime.time` class represents a time of day without a date.

```python
from datetime import time

meeting_time = time(14, 30, 0)

print(meeting_time)
print(type(meeting_time))
```

Constructor:

```python
time(hour=0, minute=0, second=0, microsecond=0, tzinfo=None, *, fold=0)
```

Valid ranges:
- Hour: 0–23.
- Minute: 0–59.
- Second: 0–59.
- Microsecond: 0–999999.

### 5.1 Access time attributes

```python
from datetime import time

meeting_time = time(14, 30, 45, 500000)

print(meeting_time.hour)
print(meeting_time.minute)
print(meeting_time.second)
print(meeting_time.microsecond)
```

### 5.2 Format a time

```python
from datetime import time

meeting_time = time(14, 30)

print(meeting_time.strftime("%H:%M"))
print(meeting_time.strftime("%I:%M %p"))
```

## 6. The `datetime` class

A `datetime` object combines a calendar date and a time.

### 6.1 Create a specific datetime

```python
from datetime import datetime

event = datetime(2026, 12, 7, 14, 30, 0)

print(event)
```

Constructor:

```python
datetime(
    year, month, day,
    hour=0, minute=0, second=0,
    microsecond=0, tzinfo=None, *, fold=0
)
```

### 6.2 Get the current local datetime: `datetime.now()`

```python
from datetime import datetime

current = datetime.now()

print(current)
print(type(current))
```

It returns a naive datetime by default, using the system's local time.

### 6.3 Get the current UTC datetime

```python
from datetime import datetime, timezone

utc_now = datetime.now(timezone.utc)

print(utc_now)
```

This returns an aware datetime in UTC.

### 6.4 Extract date and time

```python
from datetime import datetime

current = datetime.now()

print(current.date())
print(current.time())
```

- `.date()` returns a `date` object.
- `.time()` returns a `time` object without the datetime's time-zone information.

### 6.5 Combine a date and time: `datetime.combine()`

```python
from datetime import date, time, datetime

event_date = date(2026, 12, 7)
event_time = time(15, 45)

event_datetime = datetime.combine(event_date, event_time)

print(event_datetime)
```

It creates a datetime from a date and a time. An optional `tzinfo` argument can supply time-zone information.

## 7. Formatting dates and times with `strftime()`

`strftime()` means **string format time**. It converts a date/time object into a string.

### 7.1 Common format codes

| Code | Meaning | Example |
|---|---|---|
| `%Y` | Four-digit year | `2026` |
| `%y` | Two-digit year | `26` |
| `%m` | Month number | `12` |
| `%B` | Full month name | `December` |
| `%b` | Abbreviated month | `Dec` |
| `%d` | Day of month | `07` |
| `%A` | Full weekday name | `Monday` |
| `%a` | Abbreviated weekday | `Mon` |
| `%H` | Hour, 24-hour clock | `14` |
| `%I` | Hour, 12-hour clock | `02` |
| `%M` | Minute | `30` |
| `%S` | Second | `45` |
| `%f` | Microsecond | `500000` |
| `%p` | AM/PM marker | `PM` |
| `%j` | Day of year | `341` |
| `%U` | Week number, Sunday as first day | Depends on date |
| `%W` | Week number, Monday as first day | Depends on date |
| `%c` | Locale's date and time representation | Locale-dependent |
| `%x` | Locale's date representation | Locale-dependent |
| `%X` | Locale's time representation | Locale-dependent |
| `%z` | UTC offset | `+0530` |
| `%Z` | Time-zone name | Depends on platform/time zone |
| `%%` | Literal percent sign | `%` |

Example:

```python
from datetime import datetime

now = datetime.now()

formatted = now.strftime("%A, %d %B %Y at %I:%M:%S %p")
print(formatted)
```

The exact output depends on the current date/time and locale.

### 7.2 Format for filenames

```python
from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"backup_{timestamp}.zip"

print(filename)
```

Using hyphens and underscores avoids characters such as `:` that are not permitted in ordinary Windows filenames.

## 8. Parse strings into dates and times with `strptime()`

`strptime()` means **string parse time**. It converts a string into a date/time object using a specified format.

### Syntax

```python
datetime.strptime(date_string, format)
```

Example:

```python
from datetime import datetime

date_text = "07-12-2026"

parsed_date = datetime.strptime(date_text, "%d-%m-%Y")

print(parsed_date)
print(type(parsed_date))
```

It returns a `datetime` object.

### 8.1 Parse different formats

```python
from datetime import datetime

date_text = "December 07, 2026"
parsed = datetime.strptime(date_text, "%B %d, %Y")

print(parsed)
```

### 8.2 Handle invalid date strings

```python
from datetime import datetime

date_text = "31-02-2026"

try:
    parsed = datetime.strptime(date_text, "%d-%m-%Y")
    print(parsed)
except ValueError as error:
    print("Invalid date:", error)
```

`strptime()` raises `ValueError` when the text does not match the format or represents an invalid date.

### 8.3 `strftime()` vs `strptime()`

| Method | Conversion | Example |
|---|---|---|
| `strftime()` | Date/time object → string | `date_obj.strftime("%d-%m-%Y")` |
| `strptime()` | String → datetime object | `datetime.strptime(text, "%d-%m-%Y")` |

Remember:
- `strftime`: format an object as text.
- `strptime`: parse text into an object.

## 9. The `timedelta` class

A `timedelta` represents a duration or difference between dates and times.

```python
from datetime import timedelta
```

### 9.1 Create a duration

```python
from datetime import timedelta

duration = timedelta(days=5, hours=3, minutes=30)

print(duration)
```

Constructor:

```python
timedelta(
    days=0,
    seconds=0,
    microseconds=0,
    milliseconds=0,
    minutes=0,
    hours=0,
    weeks=0
)
```

It normalizes values internally into days, seconds, and microseconds.

### 9.2 Add days to a date

```python
from datetime import date, timedelta

today = date.today()
future_date = today + timedelta(days=10)

print(today)
print(future_date)
```

### 9.3 Subtract days from a date

```python
from datetime import date, timedelta

today = date.today()
previous_date = today - timedelta(days=7)

print(previous_date)
```

### 9.4 Add hours to a datetime

```python
from datetime import datetime, timedelta

now = datetime.now()
later = now + timedelta(hours=2)

print(later)
```

### 9.5 Find the difference between dates

```python
from datetime import date

start_date = date(2026, 1, 1)
end_date = date(2026, 12, 7)

difference = end_date - start_date

print(difference)
print(difference.days)
```

Subtracting two dates returns a `timedelta`.

### 9.6 Find the difference between datetimes

```python
from datetime import datetime

start = datetime(2026, 12, 7, 9, 0)
end = datetime(2026, 12, 7, 17, 30)

difference = end - start

print(difference)
print(difference.total_seconds())
```

`total_seconds()` returns the total duration in seconds, including fractional seconds. The `.seconds` attribute is only the normalized remainder within a day; it is not the total number of seconds in a multi-day duration.

### 9.7 Useful `timedelta` attributes and methods

| Attribute / method | Meaning |
|---|---|
| `.days` | Whole-day component |
| `.seconds` | Remaining seconds after normalized days |
| `.microseconds` | Remaining microseconds |
| `.total_seconds()` | Total duration expressed in seconds |

## 10. Comparing dates and times

Date, time, and datetime objects support comparison when their types and time-zone conditions are compatible.

```python
from datetime import date

date_one = date(2026, 12, 1)
date_two = date(2026, 12, 7)

print(date_one < date_two)
print(date_one == date_two)
```

Example: check whether a deadline has passed.

```python
from datetime import date

deadline = date(2026, 12, 10)
today = date.today()

if today > deadline:
    print("Deadline has passed")
else:
    print("Deadline is not over")
```

For aware datetimes, comparisons account for their represented instants. Comparing a naive datetime with an aware datetime raises `TypeError`. Avoid mixing naive and aware values.

## 11. Time zones with `datetime.timezone`

A time zone provides information about the offset from UTC.

### 11.1 UTC timezone

```python
from datetime import datetime, timezone

utc_now = datetime.now(timezone.utc)
print(utc_now)
```

### 11.2 Fixed UTC offset

```python
from datetime import datetime, timezone, timedelta

india_timezone = timezone(timedelta(hours=5, minutes=30))

india_time = datetime.now(india_timezone)
print(india_time)
```

This represents a fixed offset of UTC+05:30. It is sufficient for a fixed-offset zone, but it does not represent all historical or future daylight-saving and regional time-zone rules.

### 11.3 Convert an aware datetime with `astimezone()`

```python
from datetime import datetime, timezone, timedelta

utc_now = datetime.now(timezone.utc)
india_timezone = timezone(timedelta(hours=5, minutes=30))

india_time = utc_now.astimezone(india_timezone)

print("UTC:", utc_now)
print("UTC+05:30:", india_time)
```

`astimezone()` returns a datetime representing the same instant in another time zone.

### 11.4 Use `zoneinfo` for regional time zones

For real-world regional time-zone rules, Python provides `zoneinfo` (available in Python 3.9+).

```python
from datetime import datetime
from zoneinfo import ZoneInfo

new_york_time = datetime.now(ZoneInfo("America/New_York"))
print(new_york_time)
```

Another example:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

india_time = datetime.now(ZoneInfo("Asia/Kolkata"))
print(india_time)
```

`ZoneInfo` uses the system's time-zone database when available. Some systems may need the `tzdata` package installed to provide the database.

### 11.5 Convert between time zones

```python
from datetime import datetime
from zoneinfo import ZoneInfo

utc_now = datetime.now(ZoneInfo("UTC"))

india_time = utc_now.astimezone(ZoneInfo("Asia/Kolkata"))
london_time = utc_now.astimezone(ZoneInfo("Europe/London"))

print("UTC:", utc_now)
print("India:", india_time)
print("London:", london_time)
```

When storing events that represent real moments, a common approach is to store an aware UTC datetime and convert it to the user's local time for display.

## 12. The `time` module

The separate `time` module provides functions for timestamps, delays, and clock measurements.

```python
import time
```

## 13. Important functions from the `time` module

### 13.1 `time.time()`

Returns the current time as seconds since the Unix epoch.

```python
import time

timestamp = time.time()
print(timestamp)
```

**Arguments:** None.  
**Returns:** A floating-point timestamp.

Convert a timestamp to a readable local datetime:

```python
import time
from datetime import datetime

timestamp = time.time()
readable = datetime.fromtimestamp(timestamp)

print(readable)
```

### 13.2 `time.sleep(seconds)`

Pauses the current thread for at least the specified number of seconds.

```python
import time

print("Starting...")
time.sleep(3)
print("Finished after the pause")
```

**Argument:** Number of seconds; can be a floating-point value.  
**Returns:** `None`.

Example:

```python
import time

time.sleep(0.5)
print("Half-second pause completed")
```

The actual pause may be longer than requested due to operating-system scheduling. `sleep()` is not a precise real-time scheduling mechanism.

### 13.3 `time.ctime([secs])`

Converts a timestamp into a readable local-time string.

```python
import time

print(time.ctime())
print(time.ctime(0))
```

If no timestamp is supplied, it uses the current time.

### 13.4 `time.localtime([secs])`

Converts a timestamp into a local-time `struct_time` object.

```python
import time

local = time.localtime()

print(local)
print(local.tm_year)
print(local.tm_mon)
print(local.tm_mday)
print(local.tm_hour)
```

Useful fields include:
- `tm_year`: year.
- `tm_mon`: month from 1 to 12.
- `tm_mday`: day of month.
- `tm_hour`: hour.
- `tm_min`: minute.
- `tm_sec`: second.
- `tm_wday`: weekday, Monday = 0.
- `tm_yday`: day of year.
- `tm_isdst`: daylight-saving indicator where applicable.

### 13.5 `time.gmtime([secs])`

Converts a timestamp into a UTC `struct_time`.

```python
import time

utc = time.gmtime()
print(utc)
print(utc.tm_year, utc.tm_mon, utc.tm_mday)
```

Difference:
- `localtime()` uses local time.
- `gmtime()` uses UTC.

### 13.6 `time.strftime(format, t=None)`

Formats a `struct_time` object as a string.

```python
import time

formatted = time.strftime("%d-%m-%Y %H:%M:%S", time.localtime())
print(formatted)
```

It uses the same general family of format codes as `datetime.strftime()`, though exact supported behavior can depend on the platform's C library.

### 13.7 `time.strptime(string, format)`

Parses a string into a `struct_time` object.

```python
import time

parsed = time.strptime("07-12-2026", "%d-%m-%Y")
print(parsed)
print(parsed.tm_year)
```

Unlike `datetime.strptime()`, this returns `struct_time`, not a `datetime` object.

### 13.8 `time.perf_counter()`

Returns a high-resolution performance counter suitable for measuring elapsed durations.

```python
import time

start = time.perf_counter()

total = sum(range(1_000_000))

end = time.perf_counter()

print("Result:", total)
print("Elapsed:", end - start, "seconds")
```

The reference point is undefined; use the difference between two readings. It is designed for measuring durations, not for getting the current calendar time.

### 13.9 `time.monotonic()`

Returns a clock value that cannot go backwards due to system clock updates.

```python
import time

start = time.monotonic()

time.sleep(1)

end = time.monotonic()

print("Elapsed:", end - start)
```

Use it for measuring elapsed time and timeouts. Like `perf_counter()`, its absolute reference point is not meaningful.

### 13.10 `time.process_time()`

Returns the CPU time consumed by the current process.

```python
import time

start = time.process_time()

total = sum(range(1_000_000))

end = time.process_time()

print("CPU time:", end - start)
```

It does not include time spent sleeping. It measures process CPU time rather than ordinary wall-clock elapsed time.

## 14. Choosing the correct clock

Different clock functions serve different purposes.

| Function | Best use | Clock characteristics |
|---|---|---|
| `time.time()` | Current timestamp | System wall clock; can change |
| `time.perf_counter()` | Benchmarking elapsed duration | High-resolution performance counter |
| `time.monotonic()` | Timeouts and elapsed duration | Monotonic; not affected by wall-clock adjustments |
| `time.process_time()` | Measuring process CPU usage | CPU time; excludes sleep |

Example: compare wall-clock duration with CPU time.

```python
import time

wall_start = time.perf_counter()
cpu_start = time.process_time()

time.sleep(1)

wall_end = time.perf_counter()
cpu_end = time.process_time()

print("Elapsed wall time:", wall_end - wall_start)
print("CPU time:", cpu_end - cpu_start)
```

The wall-clock duration includes the sleep, while CPU time generally does not.

## 15. Measuring program execution time

Use `time.perf_counter()` to measure how long a section of code takes.

```python
import time

start = time.perf_counter()

result = sum(range(1_000_000))

end = time.perf_counter()

elapsed = end - start

print("Result:", result)
print(f"Execution time: {elapsed:.6f} seconds")
```

For more reliable benchmarking:
- Run the operation multiple times.
- Avoid unrelated work inside the measured section.
- Understand that other system activity can affect timings.
- For serious benchmarking, consider Python's `timeit` module, which is covered separately if included in a later topic.

## 16. Date and time calculations in practical applications

### 16.1 Calculate age

```python
from datetime import date

birth_date = date(2004, 5, 15)
today = date.today()

age = today.year - birth_date.year

if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1

print("Age:", age)
```

This calculates completed years. It assumes ordinary calendar-date handling and does not attempt specialized rules for birthdays on leap days.

### 16.2 Calculate days until an event

```python
from datetime import date

event_date = date(2027, 1, 1)
today = date.today()

remaining = event_date - today

print("Days remaining:", remaining.days)
```

### 16.3 Check whether a year is a leap year

```python
import calendar

year = 2028

print(calendar.isleap(year))
```

The `calendar` module is a standard-library module. It is useful for calendar-specific operations and is included here as a related utility.

### 16.4 Find the next occurrence of a weekday

```python
from datetime import date, timedelta

today = date.today()
target_weekday = 0  # Monday

days_ahead = (target_weekday - today.weekday()) % 7

next_target = today + timedelta(days=days_ahead)

print(next_target)
```

This returns today if today is already the target weekday. To force the next week's occurrence when today matches, adjust the logic.

## 17. Common mistakes and best practices

### Date and datetime mistakes

1. **Confusing strings with date objects.** A string such as `"07-12-2026"` cannot be compared directly with a `date` object. Parse it first.
2. **Mixing up `strftime()` and `strptime()`.** `strftime()` formats an object; `strptime()` parses text.
3. **Using invalid date values.** A date such as February 30 is invalid and raises `ValueError`.
4. **Assuming `datetime.now()` is UTC.** It returns local time by default. Use `datetime.now(timezone.utc)` for aware UTC time.
5. **Mixing naive and aware datetimes.** Comparisons and subtraction can raise `TypeError`.
6. **Treating `.seconds` as the total duration.** Use `total_seconds()` when the total number of seconds is needed.
7. **Assuming every day has exactly 24 hours in every local time zone.** Daylight-saving transitions can create shorter or longer local days.

### Time-zone mistakes

1. **Using a fixed offset for a regional time zone.** Use `zoneinfo.ZoneInfo` for regional daylight-saving and historical rules.
2. **Storing ambiguous local times without a zone.** Prefer aware datetimes for real-world events.
3. **Assuming the local time zone is the same on every computer.** The system configuration can differ.

### Timing mistakes

1. **Using `time.time()` for precise duration measurements.** Use `perf_counter()` or `monotonic()`.
2. **Expecting `sleep()` to resume at an exact instant.** Scheduling can delay resumption.
3. **Confusing CPU time with elapsed time.** `process_time()` excludes sleeping and waiting time.

### General best practices

- Use `date` when only a calendar date is needed.
- Use `datetime` when a date and time are needed.
- Use `timedelta` for durations and date arithmetic.
- Use aware datetimes for events that represent real moments across time zones.
- Prefer UTC for storing and exchanging timestamps, then convert for display.
- Use `zoneinfo` for regional time-zone rules.
- Use `perf_counter()` for benchmarking and `monotonic()` for timeouts.
- Validate date strings and handle `ValueError`.

## 18. Function and method reference

### `datetime` module

| Class / method | Main purpose | Return value |
|---|---|---|
| `date(year, month, day)` | Create a date | `date` |
| `date.today()` | Get local current date | `date` |
| `date.weekday()` | Get weekday index | Integer, Monday = 0 |
| `date.isoweekday()` | Get ISO weekday | Integer, Monday = 1 |
| `date.replace(...)` | Return date with changed components | `date` |
| `date.strftime(format)` | Format date | String |
| `time(hour, minute, ...)` | Create time of day | `time` |
| `datetime(...)` | Create date and time | `datetime` |
| `datetime.now(tz=None)` | Get current datetime | `datetime` |
| `datetime.combine(date, time)` | Combine date and time | `datetime` |
| `datetime.strptime(text, format)` | Parse date/time string | `datetime` |
| `datetime.strftime(format)` | Format datetime | String |
| `datetime.fromtimestamp(ts, tz=None)` | Convert timestamp to datetime | `datetime` |
| `timedelta(...)` | Create duration | `timedelta` |
| `timedelta.total_seconds()` | Get total duration in seconds | Float |
| `datetime.astimezone(tz)` | Convert aware datetime to another zone | `datetime` |

### `time` module

| Function | Main purpose | Return value |
|---|---|---|
| `time.time()` | Current epoch timestamp | Float |
| `time.sleep(seconds)` | Pause current thread | `None` |
| `time.ctime(secs=None)` | Format timestamp as local string | String |
| `time.localtime(secs=None)` | Convert timestamp to local time structure | `struct_time` |
| `time.gmtime(secs=None)` | Convert timestamp to UTC structure | `struct_time` |
| `time.strftime(format, t=None)` | Format `struct_time` | String |
| `time.strptime(string, format)` | Parse text into time structure | `struct_time` |
| `time.perf_counter()` | High-resolution duration clock | Float |
| `time.monotonic()` | Monotonic duration clock | Float |
| `time.process_time()` | Process CPU time | Float |

## 19. Independent practice questions

Create your solutions in `practice.py`. Use explicit dates for repeatable exercises and handle invalid input.

### A. `date` and `time` basics

1. Print today's date using `date.today()`.
2. Create a date for your birthday.
3. Display the year, month, and day separately.
4. Display the weekday name for a given date.
5. Find the ISO weekday number for today's date.
6. Create a time object for 9:30 AM.
7. Display the hour, minute, and second of a time object.
8. Format a date as `DD-MM-YYYY`.
9. Format a time in 12-hour and 24-hour formats.
10. Create a datetime for a specific event.

### B. Formatting and parsing

11. Format the current datetime as `Monday, 07 December 2026`.
12. Format a datetime as `YYYY-MM-DD HH:MM:SS`.
13. Convert a date string in `DD-MM-YYYY` format into a datetime object.
14. Parse a string containing a month name.
15. Handle an invalid date string with `ValueError`.
16. Convert a datetime object into a filename-safe timestamp.
17. Parse a date string and display only its month and year.
18. Accept a date string from the user and validate its format.

### C. `timedelta` and date calculations

19. Calculate the date 30 days from today.
20. Calculate the date 15 days before today.
21. Find the number of days between two dates.
22. Calculate the number of days remaining until a specified event.
23. Calculate a person's completed age from a birth date.
24. Add 2 hours and 45 minutes to a datetime.
25. Calculate the duration between two datetime values.
26. Convert a duration into total seconds, minutes, and hours.
27. Find the date of the next Monday.
28. Calculate the date after 12 weeks.
29. Create a simple due-date calculator using a start date and number of days.

### D. Time zones and timestamps

30. Print the current UTC datetime.
31. Print the current time in the `Asia/Kolkata` time zone using `zoneinfo`.
32. Display the same instant in UTC, India, and London.
33. Convert a timestamp into a local datetime.
34. Convert an aware datetime into another time zone.
35. Explain through a program why naive and aware datetime comparisons should not be mixed.
36. Display the current Unix timestamp.
37. Convert a timestamp to a readable string.

### E. `time` module and timing

38. Pause a program for two seconds using `time.sleep()`.
39. Print the local time using `time.localtime()`.
40. Print UTC time using `time.gmtime()`.
41. Format a `struct_time` object with `time.strftime()`.
42. Parse a date string using `time.strptime()`.
43. Measure the execution time of a loop using `time.perf_counter()`.
44. Compare wall-clock elapsed time and process CPU time for a program that sleeps.
45. Build a simple countdown using `time.sleep()`.

### F. Integrated programs

46. Build an age calculator.
47. Build an event countdown calculator.
48. Build a date-based reminder message generator.
49. Build a program that records an event in UTC and displays it in the user's selected time zone.
50. Build a simple time-tracking utility that measures how long a task takes.

## 20. Interview and revision questions

1. What is the purpose of Python's `datetime` module?
2. What is the difference between `date`, `time`, and `datetime`?
3. What is a `timedelta` object?
4. What is the Unix epoch?
5. What is a timestamp?
6. What is the difference between a naive and an aware datetime?
7. What does `date.today()` return?
8. What does `datetime.now()` return?
9. How do you obtain the current UTC datetime?
10. What is the difference between `strftime()` and `strptime()`?
11. What does `%Y` represent in a date format?
12. What is the difference between `%H` and `%I`?
13. How can you parse a date string into a datetime object?
14. What exception may be raised when parsing an invalid date?
15. How can you calculate the number of days between two dates?
16. What is the difference between `timedelta.seconds` and `timedelta.total_seconds()`?
17. How do you add seven days to a date?
18. How do you calculate a person's age using `date`?
19. What is UTC?
20. What is a time-zone offset?
21. Why is a fixed UTC offset not always sufficient for regional time zones?
22. What is the purpose of `zoneinfo`?
23. How do you convert an aware datetime to another time zone?
24. Why is storing timestamps in UTC often useful?
25. What is the purpose of Python's `time` module?
26. What does `time.time()` return?
27. What does `time.sleep()` do?
28. What is the difference between `time.localtime()` and `time.gmtime()`?
29. What does `time.perf_counter()` measure?
30. What is the difference between `time.perf_counter()` and `time.monotonic()`?
31. What does `time.process_time()` measure?
32. Why should `time.time()` generally not be used for precise benchmarking?
33. Why can `time.sleep(1)` take slightly longer than one second?
34. What is the difference between wall-clock time and CPU time?
35. How would you measure the execution time of a Python function?

## 21. Quick summary

- `datetime` handles dates, times, datetimes, and durations.
- `date.today()` returns the current local date.
- `datetime.now()` returns the current local datetime.
- `datetime.now(timezone.utc)` returns an aware UTC datetime.
- `strftime()` converts date/time objects into strings.
- `strptime()` parses strings into datetime objects.
- `timedelta` represents durations and supports date/time arithmetic.
- Use `total_seconds()` to get the full duration in seconds.
- Naive and aware datetimes should not be mixed.
- Use `zoneinfo` for regional time-zone rules.
- `time.time()` provides an epoch timestamp.
- `time.sleep()` pauses the current thread.
- `time.perf_counter()` is suitable for benchmarking elapsed time.
- `time.monotonic()` is suitable for elapsed-time measurements and timeouts.
- `time.process_time()` measures CPU time rather than wall-clock duration.
