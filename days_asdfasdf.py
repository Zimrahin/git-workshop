def is_leap(year):
    if year % 100 == 0:
        return year % 400 == 0
    return year % 4 == 0


def days_between(start, end):
    total = 0
    for year in range(start, end):
        total += 366 if is_leap(year) else 365
    return total


def leap_years(start, end):
    return [y for y in range(start, end) if is_leap(y)]


print(days_between(1900, 2000))
print(leap_years(1896, 1912))
