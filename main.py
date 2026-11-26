"""Entry for make.fun's The Comment Above the Code bounty.

Prints one line — the comment a developer would leave above fragile
production code — and saves it to /output/entry.txt. The line is a
single constant, so the output is the same on every run.
Python 3.13, standard library only.
"""

LINE = "// Do not touch: the tests pass because they test the bug, not the code. Fixing it breaks production, the tests, and my will to live."

assert "\n" not in LINE and len(LINE) <= 200

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    pass
