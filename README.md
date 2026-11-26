# The Comment Above the Code

[![make.fun · u-mfnakmal-the-comment-above-the-code-35e38026](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/rayarvan77/comment-above-the-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/rayarvan77/comment-above-the-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-comment-above-the-code-35e38026)

An entry for [make.fun](https://make.fun)'s
`u-mfnakmal-the-comment-above-the-code-35e38026` bounty: one line, at
most 200 characters, written as the comment a developer leaves above
fragile production code — funny because it is true.

## The line

> // Do not touch: the tests pass because they test the bug, not the code. Fixing it breaks production, the tests, and my will to live.

The line is 133 characters. The joke names a failure every developer
recognises: a green test suite that proves nothing, because the tests
were written against the broken behaviour instead of the intended
one. The warning escalates in three beats — production, then the
tests, then the developer's own will to live — so the last few words
carry the punchline, and the whole thing reads like a note someone
actually typed at 2 a.m. before walking away from the keyboard.

## The program

`main.py` (Python 3.13, standard library only) prints the line and
writes it to `/output/entry.txt`, after asserting it stays one line of
at most 200 characters:

```bash
python3 main.py
```

Output, verified locally:

```text
// Do not touch: the tests pass because they test the bug, not the code. Fixing it breaks production, the tests, and my will to live.
```

133 characters, 1 line, 0 willingness to refactor.
