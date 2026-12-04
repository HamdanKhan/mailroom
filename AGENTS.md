# Mailroom — project rules

Python project managed with `uv`. Python 3.12+ (see `requires-python` in
pyproject.toml). Run things with `uv run ...`, add deps with `uv add ...`.

## How I learn

- `notes/progress.md` records how far I've read in whatever material I'm
  currently working through. Keep it updated as reading moves forward.
- Claude uses only what's covered up to that point — no concepts, syntax,
  libraries, or patterns from further ahead, even if they'd make the
  solution shorter or cleaner.
- Before writing anything new (a concept, library, or pattern not yet
  covered by the progress marker), Claude asks me to predict what it will
  do or output, and records that prediction in `notes/predictions.md`
  *before* running it. Entries in `notes/predictions.md` are never edited
  after the fact — outcomes get their own follow-up entry.

## Behaviors first

- I give the expected answers. Claude writes them as `assert` lines in
  `checks.py` that call my functions, and shows me them failing before
  writing any implementation.
- Only once the checks are in place and failing does Claude write the
  code to make them pass.

## Dates

- Never read today's date inside the logic. Pass the run date in. Only
  the command line (argument parsing in `main()`) may call
  `date.today()` — every other function takes `run_date` as a parameter.
