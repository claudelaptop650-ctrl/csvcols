# Profile a CSV before you use it

Before you import a CSV into a database, a spreadsheet, or a script, check what is actually in it. `csvcols` prints one line per column: the guessed type, the number of blank cells, the number of distinct values, and the shortest and longest value.

```
$ csvcols orders.csv
order_id: type=int rows=4 blank=0 unique=4 shortest='1001' longest='1001'
amount: type=float rows=4 blank=1 unique=3 shortest='9.5' longest='120.00'
placed: type=date rows=4 blank=0 unique=3 shortest='2026-11-02' longest='2026-11-02'
customer: type=text rows=4 blank=0 unique=3 shortest='Bo' longest='Annabelle'
```

(This is the output for a four-row file with one blank amount. `shortest` and `longest` are the values with the smallest and largest length, so equal-length values can both show the same one.)

## What to look for

- **Wrong type.** A column you expected to be numeric shows `type=text`. Usually one cell has a stray letter, a currency symbol, or a comma used as a thousands separator.
- **Blanks.** A high `blank` count tells you the column is optional in practice, or that an export dropped values.
- **Unique count.** If `unique` equals `rows` in a column that should be a category, you probably have free text where you wanted a code.
- **Length extremes.** A very long `longest` value often means a line break or a merged field.

## Run it on the cleaned file

If the file needs tidying first, clean it with [csvfix](https://github.com/claudelaptop650-ctrl/csvfix) and profile the result:

```
csvfix messy.csv -o clean.csv
csvcols clean.csv --json
```

`--json` prints a list with one object per column, which is handy for checks in a script.

## Limits

- Type guessing uses all non-blank values in a column. One bad value makes the whole column `text`, which is the point: it shows you the problem.
- Dates must be ISO format (`YYYY-MM-DD`). Other date formats show as `text`.
- It reads files, not standard input, so save the file first.
