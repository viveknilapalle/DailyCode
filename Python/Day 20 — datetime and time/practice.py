"""
datetime_practice.py
--------------------
50 practice demos on dates, times, time zones and timing in Python.

  A - date and time basics            (Q1-10)
  B - Formatting and parsing          (Q11-18)
  C - timedelta and calculations      (Q19-29)
  D - Time zones and timestamps       (Q30-37)
  E - The time module and timing      (Q38-45)
  F - Integrated programs             (Q46-50)

"""

import calendar
import json
import re
import sys
import time
from datetime import date, datetime, time as dtime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

# ======================================================================
#  Registry: the @question decorator stores each demo in QUESTIONS
# ======================================================================
QUESTIONS = {}  # {number: (title, function)}

SECTIONS = [
    ("A - date and time Basics", 1, 10),
    ("B - Formatting and Parsing", 11, 18),
    ("C - timedelta and Calculations", 19, 29),
    ("D - Time Zones and Timestamps", 30, 37),
    ("E - The time Module and Timing", 38, 45),
    ("F - Integrated Programs", 46, 50),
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
DATA = Path(__file__).resolve().parent / "datetime_files"

BIRTHDAY = date(2004, 8, 15)        # <-- change this to your own birthday
EVENT_DATE = date(2027, 1, 26)      # sample event used by the countdown demos

FALLBACK_ZONES = {
    "UTC": timezone.utc,
    "Asia/Kolkata": timezone(timedelta(hours=5, minutes=30), "IST"),   # India has no daylight saving
}


def get_zone(name):
    """Return a tzinfo for `name`, with a helpful error if it is unknown."""
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError, OSError):
        if name in FALLBACK_ZONES:
            return FALLBACK_ZONES[name]
        raise ZoneInfoNotFoundError(
            f"Time zone {name!r} was not found. Check the spelling (e.g. Europe/London) "
            f"or run: pip install tzdata")


def parse_ddmmyyyy(text):
    """Strictly parse DD-MM-YYYY into a date; raises ValueError with a clear reason."""
    text = text.strip()
    if not re.fullmatch(r"\d{2}-\d{2}-\d{4}", text):
        raise ValueError("Use the format DD-MM-YYYY, for example 05-03-2026")
    try:
        return datetime.strptime(text, "%d-%m-%Y").date()
    except ValueError:
        raise ValueError(f"{text} is not a real calendar date") from None


def ask_date(prompt, default=None):
    """Ask until a valid DD-MM-YYYY date is typed (Enter uses `default` if given)."""
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        try:
            return parse_ddmmyyyy(text)
        except ValueError as err:
            print("  Invalid date:", err)


def age_breakdown(birth, today):
    """Completed years, months and days between two dates."""
    years = today.year - birth.year
    months = today.month - birth.month
    days = today.day - birth.day
    if days < 0:
        months -= 1
        days += (today.replace(day=1) - timedelta(days=1)).day    # days in the previous month
    if months < 0:
        years -= 1
        months += 12
    return years, months, days


def next_birthday(birth, today):
    """The next date on which `birth` recurs (Feb 29 birthdays use 1 March in common years)."""
    for year in (today.year, today.year + 1):
        try:
            candidate = birth.replace(year=year)
        except ValueError:
            candidate = date(year, 3, 1)
        if candidate >= today:
            return candidate


def days_until(target, today=None):
    return (target - (today or date.today())).days


def format_duration(seconds):
    """3725.4 -> '1h 02m 05s'; short durations keep one decimal (4.3 -> '4.3s')."""
    if seconds < 60:
        return f"{seconds:.1f}s"
    seconds = int(round(seconds))
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}h {minutes:02d}m {secs:02d}s"
    if minutes:
        return f"{minutes}m {secs:02d}s"
    return f"{secs}s"


# ======================================================================
#  A - date AND time BASICS
# ======================================================================
@question(1, "Today's date: date.today()")
def q1():
    today = date.today()
    print(today)
    print("Type:", type(today).__name__)


@question(2, "Create a date for your birthday")
def q2():
    print("Birthday:", BIRTHDAY)
    print("Same date built from parts:", date(year=2004, month=8, day=15))
    print("(Edit BIRTHDAY near the top of the file to use your own.)")


@question(3, "Year, month and day separately")
def q3():
    today = date.today()
    print("Year :", today.year)
    print("Month:", today.month)
    print("Day  :", today.day)


@question(4, "Weekday name for a given date")
def q4():
    for d in (date(2026, 12, 25), date(2027, 1, 26), date.today()):
        print(f"{d}  ->  {d.strftime('%A')}  (also: {calendar.day_name[d.weekday()]})")


@question(5, "ISO weekday number")
def q5():
    today = date.today()
    print("Today:", today.strftime("%A"))
    print("isoweekday():", today.isoweekday(), "(Monday = 1 ... Sunday = 7)")
    print("weekday()   :", today.weekday(), "(Monday = 0 ... Sunday = 6)")
    iso = today.isocalendar()
    print(f"ISO calendar: year {iso[0]}, week {iso[1]}, day {iso[2]}")


@question(6, "Create a time object for 9:30 AM")
def q6():
    morning = dtime(9, 30)
    print(morning)
    print("Type:", type(morning).__name__)


@question(7, "Hour, minute and second of a time")
def q7():
    t = dtime(14, 45, 30)
    print("Hour  :", t.hour)
    print("Minute:", t.minute)
    print("Second:", t.second)


@question(8, "Format a date as DD-MM-YYYY")
def q8():
    d = date(2026, 3, 5)
    print("strftime:", d.strftime("%d-%m-%Y"))
    print("f-string:", f"{d:%d-%m-%Y}")
    print("Default :", d)


@question(9, "12-hour and 24-hour time formats")
def q9():
    for t in (dtime(9, 30), dtime(14, 5), dtime(0, 15), dtime(12, 0)):
        print(f"24-hour {t:%H:%M}  ->  12-hour {t:%I:%M %p}")


@question(10, "datetime for a specific event")
def q10():
    event = datetime(2027, 3, 15, 14, 30)
    print("Event :", event)
    print("Date  :", event.date(), "| Time:", event.time())
    print("Nice  :", event.strftime("%A, %d %B %Y at %I:%M %p"))


# ======================================================================
#  B - FORMATTING AND PARSING
# ======================================================================
@question(11, "Format as 'Monday, 07 December 2026'")
def q11():
    now = datetime.now()
    print(now.strftime("%A, %d %B %Y"))
    print("Fixed example:", datetime(2026, 12, 7).strftime("%A, %d %B %Y"))


@question(12, "Format as YYYY-MM-DD HH:MM:SS")
def q12():
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("isoformat    :", datetime.now().isoformat(sep=" ", timespec="seconds"))


@question(13, "Parse DD-MM-YYYY into a datetime")
def q13():
    result = datetime.strptime("25-12-2026", "%d-%m-%Y")
    print(result, "->", type(result).__name__)
    print("Weekday:", result.strftime("%A"))


@question(14, "Parse a string with a month name")
def q14():
    samples = [("15 March 2026", "%d %B %Y"), ("Mar 15, 2026", "%b %d, %Y"),
               ("March 15, 2026 3:45 PM", "%B %d, %Y %I:%M %p")]
    for text, pattern in samples:
        print(f"{text!r:<28} with {pattern!r:<22} -> {datetime.strptime(text, pattern)}")


@question(15, "Handle an invalid date string")
def q15():
    for text in ("31-02-2026", "2026/12/01", "hello", "32-01-2026"):
        try:
            print(text, "->", datetime.strptime(text, "%d-%m-%Y").date())
        except ValueError as err:
            print(f"{text!r:<14} -> ValueError: {err}")


@question(16, "Filename-safe timestamp")
def q16():
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    print("Timestamp:", stamp)
    print("Filename :", f"backup_{stamp}.zip")
    print("(No colons or spaces, so it works on Windows, macOS and Linux.)")


@question(17, "Show only month and year")
def q17():
    parsed = datetime.strptime("25-12-2026", "%d-%m-%Y")
    print(parsed.strftime("%B %Y"))
    print("Short:", parsed.strftime("%b-%Y"))
    print("Numbers:", parsed.month, parsed.year)


@question(18, "Validate a date typed by the user")
def q18():
    while True:
        text = input("Enter a date as DD-MM-YYYY (blank to stop): ").strip()
        if not text:
            print("Stopped.")
            return
        try:
            valid = parse_ddmmyyyy(text)
        except ValueError as err:
            print("  Invalid:", err)
            continue
        print(f"  Valid! That is {valid:%A, %d %B %Y}.")
        return


# ======================================================================
#  C - timedelta AND CALCULATIONS
# ======================================================================
@question(19, "Date 30 days from today")
def q19():
    today = date.today()
    print("Today        :", today)
    print("30 days later:", today + timedelta(days=30))


@question(20, "Date 15 days before today")
def q20():
    today = date.today()
    print("Today          :", today)
    print("15 days earlier:", today - timedelta(days=15))


@question(21, "Days between two dates")
def q21():
    start, end = date(2026, 1, 1), date(2026, 12, 31)
    gap = end - start                     # subtracting dates gives a timedelta
    print(f"{start} to {end}: {gap.days} days")
    print("Type of the result:", type(gap).__name__)


@question(22, "Days remaining until an event")
def q22():
    today = date.today()
    remaining = days_until(EVENT_DATE, today)
    print(f"Event date: {EVENT_DATE:%A, %d %B %Y}")
    if remaining > 0:
        print(f"{remaining} days to go ({remaining // 7} weeks and {remaining % 7} days)")
    elif remaining == 0:
        print("It is today!")
    else:
        print(f"The event was {-remaining} days ago.")


@question(23, "Completed age from a birth date")
def q23():
    today = date.today()
    years, months, days = age_breakdown(BIRTHDAY, today)
    print(f"Born {BIRTHDAY}, today {today}")
    print(f"Completed age: {years} years, {months} months, {days} days")
    simple = today.year - BIRTHDAY.year - ((today.month, today.day) < (BIRTHDAY.month, BIRTHDAY.day))
    print("Age in whole years (shortcut formula):", simple)


@question(24, "Add 2 hours 45 minutes")
def q24():
    start = datetime(2026, 12, 15, 21, 30)
    end = start + timedelta(hours=2, minutes=45)
    print("Start:", start)
    print("End  :", end, "<- note the date rolled over to the next day")


@question(25, "Duration between two datetimes")
def q25():
    start = datetime(2026, 12, 15, 9, 0)
    end = datetime(2026, 12, 17, 17, 45, 30)
    print("Duration:", end - start)
    print("Days part:", (end - start).days, "| seconds part:", (end - start).seconds)


@question(26, "Duration as seconds, minutes and hours")
def q26():
    duration = datetime(2026, 12, 17, 17, 45, 30) - datetime(2026, 12, 15, 9, 0)
    seconds = duration.total_seconds()
    print("Total seconds:", seconds)
    print("Total minutes:", round(seconds / 60, 2))
    print("Total hours  :", round(seconds / 3600, 2))
    print("Tip: use total_seconds(), not .seconds, which ignores whole days.")


@question(27, "Date of the next Monday")
def q27():
    today = date.today()
    days_ahead = (0 - today.weekday()) % 7 or 7     # Monday is 0; if today is Monday, use next week
    print(f"Today      : {today:%A, %d-%m-%Y}")
    print(f"Next Monday: {today + timedelta(days=days_ahead):%A, %d-%m-%Y}")


@question(28, "Date after 12 weeks")
def q28():
    today = date.today()
    print("Today        :", today)
    print("After 12 weeks:", today + timedelta(weeks=12))


@question(29, "Due-date calculator")
def q29():
    start = ask_date("Start date DD-MM-YYYY (Enter = today): ", default=date.today())
    while True:
        try:
            days = int(input("Number of days until due: "))
            break
        except ValueError:
            print("  Please type a whole number.")
    due = start + timedelta(days=days)
    print(f"Start: {start:%A, %d %B %Y}")
    print(f"Due  : {due:%A, %d %B %Y}")
    if due.weekday() >= 5:
        print("Note: the due date falls on a weekend.")


# ======================================================================
#  D - TIME ZONES AND TIMESTAMPS
# ======================================================================
@question(30, "Current UTC datetime")
def q30():
    now_utc = datetime.now(timezone.utc)
    print(now_utc)
    print("tzinfo:", now_utc.tzinfo, "| offset:", now_utc.utcoffset())


@question(31, "Current time in Asia/Kolkata")
def q31():
    now_india = datetime.now(get_zone("Asia/Kolkata"))
    print(now_india)
    print("Formatted:", now_india.strftime("%d-%m-%Y %I:%M:%S %p %Z (UTC%z)"))


@question(32, "Same instant in UTC, India and London")
def q32():
    instants = {
        "Right now": datetime.now(timezone.utc),
        "1 July 2026 12:00 UTC": datetime(2026, 7, 1, 12, 0, tzinfo=timezone.utc),
    }
    for label, instant in instants.items():
        print(label)
        print("  UTC     :", instant.strftime("%Y-%m-%d %H:%M %Z"))
        print("  India   :", instant.astimezone(get_zone("Asia/Kolkata")).strftime("%Y-%m-%d %H:%M %Z"))
        try:
            print("  London  :", instant.astimezone(get_zone("Europe/London")).strftime("%Y-%m-%d %H:%M %Z"))
        except ZoneInfoNotFoundError as err:
            print("  London  :", err.args[0])
    print("\nIn July London shows BST (UTC+1) because of daylight saving; India stays at UTC+5:30.")


@question(33, "Timestamp to local datetime")
def q33():
    timestamp = 1_700_000_000
    print("Timestamp     :", timestamp)
    print("Local time    :", datetime.fromtimestamp(timestamp), "(your computer's time zone)")
    print("UTC           :", datetime.fromtimestamp(timestamp, tz=timezone.utc))


@question(34, "Convert an aware datetime to another zone")
def q34():
    meeting = datetime(2026, 12, 15, 10, 0, tzinfo=get_zone("Asia/Kolkata"))
    print("India     :", meeting)
    print("UTC       :", meeting.astimezone(timezone.utc))
    try:
        print("New York  :", meeting.astimezone(get_zone("America/New_York")))
    except ZoneInfoNotFoundError as err:
        print("New York  :", err.args[0])


@question(35, "Why not mix naive and aware datetimes")
def q35():
    naive = datetime(2026, 12, 15, 10, 0)
    aware = datetime(2026, 12, 15, 10, 0, tzinfo=timezone.utc)
    print("naive tzinfo:", naive.tzinfo, "| aware tzinfo:", aware.tzinfo)
    print("naive == aware:", naive == aware, "<- silently False, never equal")
    for label, operation in (("naive < aware ", lambda: naive < aware),
                             ("aware - naive ", lambda: aware - naive)):
        try:
            operation()
        except TypeError as err:
            print(f"{label}: TypeError - {err}")
    print("\nA naive value has no zone, so Python cannot know which instant it means.")
    print("Fix: make both aware, e.g. naive.replace(tzinfo=timezone.utc) if you know the zone:")
    print("  ", naive.replace(tzinfo=timezone.utc) == aware)


@question(36, "Current Unix timestamp")
def q36():
    print("time.time()              :", time.time())
    print("Whole seconds            :", int(time.time()))
    print("From an aware datetime   :", int(datetime.now(timezone.utc).timestamp()))
    print("(Seconds since 1 January 1970, 00:00 UTC.)")


@question(37, "Timestamp to a readable string")
def q37():
    timestamp = 1_800_000_000
    moment = datetime.fromtimestamp(timestamp, tz=get_zone("Asia/Kolkata"))
    print("Timestamp:", timestamp)
    print("Readable :", moment.strftime("%A, %d %B %Y, %I:%M:%S %p %Z"))


# ======================================================================
#  E - THE time MODULE AND TIMING
# ======================================================================
@question(38, "Pause for two seconds: sleep()")
def q38():
    print("Waiting for 2 seconds...")
    start = time.perf_counter()
    time.sleep(2)
    print(f"Done after {time.perf_counter() - start:.2f} seconds.")


@question(39, "time.localtime()")
def q39():
    now = time.localtime()
    print(now)
    print(f"Year {now.tm_year}, month {now.tm_mon}, day {now.tm_mday}, "
          f"{now.tm_hour:02d}:{now.tm_min:02d}:{now.tm_sec:02d}")
    print("Day of week (Monday=0):", now.tm_wday, "| daylight saving flag:", now.tm_isdst)


@question(40, "time.gmtime() (UTC)")
def q40():
    utc = time.gmtime()
    print(utc)
    print(f"UTC now: {utc.tm_hour:02d}:{utc.tm_min:02d}:{utc.tm_sec:02d}")


@question(41, "Format a struct_time with strftime()")
def q41():
    now = time.localtime()
    print(time.strftime("%Y-%m-%d %H:%M:%S", now))
    print(time.strftime("%A, %d %B %Y", now))
    print(time.strftime("%I:%M %p", now))


@question(42, "Parse a date string with strptime()")
def q42():
    parsed = time.strptime("25-12-2026 18:30", "%d-%m-%Y %H:%M")
    print(parsed)
    print("Year:", parsed.tm_year, "| month:", parsed.tm_mon, "| day:", parsed.tm_mday)
    print("Back to text:", time.strftime("%d %B %Y, %I:%M %p", parsed))


@question(43, "Time a loop with perf_counter()")
def q43():
    start = time.perf_counter()
    total = 0
    for number in range(1_000_000):
        total += number * number
    elapsed = time.perf_counter() - start
    print("Sum of squares:", total)
    print(f"Loop took {elapsed:.4f} seconds")


@question(44, "Wall-clock time vs CPU time")
def q44():
    wall_start, cpu_start = time.perf_counter(), time.process_time()
    time.sleep(1)                                    # waiting uses almost no CPU
    sum(n * n for n in range(300_000))               # a little real work
    wall = time.perf_counter() - wall_start
    cpu = time.process_time() - cpu_start
    print(f"Wall-clock elapsed: {wall:.3f} s")
    print(f"CPU time used     : {cpu:.3f} s")
    print("The sleep counts toward wall-clock time but not CPU time.")


@question(45, "Countdown with sleep()")
def q45():
    for remaining in range(5, 0, -1):
        print(f"  {remaining}...")
        time.sleep(1)
    print("  Time's up!")


# ======================================================================
#  F - INTEGRATED PROGRAMS
# ======================================================================
@question(46, "Age calculator")
def q46():
    today = date.today()
    while True:
        birth = ask_date("Enter your birth date (DD-MM-YYYY): ")
        if birth > today:
            print("  That date is in the future.")
            continue
        break
    years, months, days = age_breakdown(birth, today)
    upcoming = next_birthday(birth, today)
    print(f"\nYou are {years} years, {months} months and {days} days old.")
    print(f"You have lived {(today - birth).days:,} days in total.")
    if upcoming == today:
        print("Happy birthday! 🎉")
    else:
        print(f"Next birthday: {upcoming:%A, %d %B %Y} (in {(upcoming - today).days} days)")


@question(47, "Event countdown calculator")
def q47():
    name = input("Event name: ").strip() or "My event"
    when = ask_date("Event date (DD-MM-YYYY): ")
    clock = input("Event time HH:MM, 24-hour (Enter = 00:00): ").strip()
    try:
        hour, minute = (int(part) for part in clock.split(":")) if clock else (0, 0)
        target = datetime.combine(when, dtime(hour, minute))
    except ValueError:
        print("Invalid time, using 00:00.")
        target = datetime.combine(when, dtime(0, 0))
    remaining = target - datetime.now()
    if remaining.total_seconds() <= 0:
        print(f"'{name}' was {format_duration(-remaining.total_seconds())} ago.")
        return
    days = remaining.days
    hours, rest = divmod(remaining.seconds, 3600)
    print(f"\n{name}: {target:%A, %d %B %Y, %I:%M %p}")
    print(f"Time left: {days} days, {hours} hours, {rest // 60} minutes")
    print(f"That is about {remaining.total_seconds() / 3600:,.1f} hours in total.")


def reminder_message(title, due, today):
    """A friendly reminder sentence based on how far away the due date is."""
    gap = (due - today).days
    if gap < 0:
        return f"OVERDUE: '{title}' was due {-gap} day{'s' if gap != -1 else ''} ago ({due:%d %b})."
    if gap == 0:
        return f"TODAY: '{title}' is due today!"
    if gap == 1:
        return f"Tomorrow: '{title}' is due ({due:%A, %d %b})."
    if gap <= 7:
        return f"Soon: '{title}' is due in {gap} days on {due:%A}."
    return f"Upcoming: '{title}' is due on {due:%d %B %Y}, {gap} days from now."


@question(48, "Date-based reminder messages")
def q48():
    today = date.today()
    tasks = [("Submit assignment", -2), ("Pay electricity bill", 0), ("Doctor appointment", 1),
             ("Team presentation", 5), ("Renew passport", 45)]
    for title, offset in tasks:
        print(reminder_message(title, today + timedelta(days=offset), today))


EVENTS_FILE = "events.json"


def load_events():
    try:
        return json.loads((DATA / EVENTS_FILE).read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_events(events):
    DATA.mkdir(exist_ok=True)
    (DATA / EVENTS_FILE).write_text(json.dumps(events, indent=2), encoding="utf-8")


def ask_zone(prompt, default="Asia/Kolkata"):
    while True:
        name = input(f"{prompt} (Enter = {default}): ").strip() or default
        try:
            return name, get_zone(name)
        except ZoneInfoNotFoundError as