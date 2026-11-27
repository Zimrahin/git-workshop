# The five commits

1. `refactor: rename count to days_between`
2. `refactor: replace the nested loop with is_leap()`
3. `fix: apply the century rule to leap years`

   ```
   A year divisible by 100 is a leap year only if it
   is also divisible by 400, so 1900 was not a leap
   year: days_between(1900, 2000) gave 36525 days
   instead of 36524.
   ```
4. `style: apply PEP 8 spacing`
5. `feat: list the leap years in a range`
