def is_leap(year):
    return year % 4 == 0


def days_between(start,end):
    total = 0
    for year in range(start,end):
        total += 366 if is_leap(year) else 365
    return total

print(days_between(1900,2000))
