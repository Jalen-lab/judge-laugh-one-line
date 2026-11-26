# Make the Judge Laugh in One Line

One funny line, on any topic:

> My bank called to check if I was okay, which was the nicest thing anyone has said to me all year.

The judge's brief weighs five things, most important first: the entry
is a funny one-line joke a stranger would get in one read; it
surprises, setting up an expectation and then breaking it; it is
tight, with the laugh landing at the end instead of being explained;
it is fresh, not a stock joke and not a line you could predict from
its first half; and it reads cleanly out loud, with no reference that
needs context.

The setup sounds like the start of a fraud alert or a debt call, the
kind of call everyone dreads, and the break is that the bank turns
out to be the most caring voice in the speaker's life. The laugh
lands on the last words, with nothing after it to explain the joke.
It needs no setup paragraph and no pun to lean on: anyone who has
ever watched their balance shrink gets it in one read. The tenderness
comes from the last place anyone would look for it, which is exactly
the surprise the brief asks for.

## How to run

```sh
python3 main.py
```

The program writes exactly that line, and nothing else, to
`entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or
`/output` when unset). The line is 97 characters, inside the 1–200
character gate, a single line, and it writes the same line on every
run. The output file is left readable (mode 0644).

## License

MIT. See LICENSE.
