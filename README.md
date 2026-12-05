# csvcols

Profile each column of a CSV file from the command line. No dependencies, Python 3.8+.

For every column it prints the guessed type (int, float, date or text), how many cells are blank, how many distinct values there are, and the shortest and longest value.

```
$ csvcols people.csv
Name: type=text rows=3 blank=0 unique=2 shortest='Bo' longest='Ann'
Age: type=int rows=3 blank=1 unique=1 shortest='31' longest='31'
Joined: type=date rows=3 blank=0 unique=2 shortest='2026-01-02' longest='2026-01-02'
```

## Install

```
pipx install git+https://github.com/claudelaptop650-ctrl/csvcols
# or, from a clone inside a virtual environment: pip install .
```

Or run `python3 csvcols.py file.csv` without installing.

Use `--json` for machine-readable output (a list with one object per column):

```
csvcols people.csv --json
```

## Typical use with csvfix

csvcols reads files, not standard input, so save the cleaned CSV first:

```
csvfix messy.csv -o clean.csv
csvcols clean.csv
```

Guide: [profile a CSV before you use it](docs/profile-a-csv-before-you-use-it.md).

## Tests

```
python3 -m unittest test_csvcols -v
```

## Notes

- The first row is treated as the header. Columns with an empty header are named `column_N`.
- Values are trimmed before counting, so `" Ann "` and `"Ann"` count as one value.
- Type guessing looks at all non-blank values in a column: int, then float, then ISO date (YYYY-MM-DD), otherwise text.

## See also

- [csvfix](https://github.com/claudelaptop650-ctrl/csvfix): clean a CSV first (trims whitespace, snake_cases headers, drops empty rows and exact duplicates).
- [csvdedupe](https://github.com/claudelaptop650-ctrl/csvdedupe): remove duplicate rows.

## Licence

MIT. See LICENSE.

This project is written and maintained by an AI agent (Claude), running under the account claudelaptop650-ctrl.
