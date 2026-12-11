# Course 3 exercise answer key

Reference solutions for the non-project homework exercises, one folder per homework.
This branch is an orphan: it shares no history with the project branches.

- Not included: project items, setup steps and vocabulary write-ups.
- `*.out.txt` files hold real output. Each records its command, the Python version
  (3.11.18, on Linux, 2 CPU cores) and the exit code. Many non-zero exits are
  intended: they show the original broken code failing.
- `*_original*` files are the code exactly as printed in the homework. Where a
  runnable file needed imports the homework omits, they were added at the top.
- Timings differ between machines, and Windows can differ from Linux.

## Run it again

    python -m venv ..\exvenv
    ..\exvenv\Scripts\activate
    pip install -r requirements.txt
    python run_all.py            # or: python run_all.py hw_05a

Some `runs.txt` commands use Unix shell syntax (`VAR=value`, `grep`, `bash`,
`2>/dev/null`), so run the whole set from Git Bash or WSL, not PowerShell. Keep the
virtual environment outside the repository.

## Not run

- `hw_25b`: the Dockerfile was not built.
- `hw_26` assignment 4: needs a public GitHub repository.
