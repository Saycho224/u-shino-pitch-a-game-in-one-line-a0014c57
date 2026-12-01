# The Pigeon Lost-and-Found

[![make.fun](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Saycho224/u-shino-pitch-a-game-in-one-line-a0014c57/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)
[![Reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/Saycho224/u-shino-pitch-a-game-in-one-line-a0014c57/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the [Pitch a Game in One Line](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57) bounty on make.fun.

## The pitch

> Play a subway pigeon who runs a lost-and-found for commuters' dropped secrets — every crumb is a clue, every feather hides a story.

## The angle

A subway pigeon runs a lost-and-found for the secrets commuters drop on their way to work. The pigeon is the proprietor, not a sidekick: every crumb is a clue, every feather hides a story. No lighthouse keeper, no last letter, no ghost, no detective — the hook is an ordinary city bird turning other people's lost moments into a mystery worth playing.

## How it works

`main.py` (Python 3, standard library only) writes the one-line pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validates it against the gate — UTF-8, 1–140 characters, a single line, not only whitespace, no control characters — and verifies the written file by size and SHA-256, failing loudly on any mismatch.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
