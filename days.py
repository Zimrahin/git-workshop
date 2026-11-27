def days_between(start,end):
    total = 0
    for year in range(start,end):
        for month in range(1, 13):
            if month == 2:
                if year % 4 == 0:
                    total += 29
                else:
                    total += 28
            elif month in [4, 6, 9, 11]:
                total += 30
            else:
                total += 31
    return total

print(days_between(1900,2000))
