# Viral AI One-Line Jokes

[![make.fun bounty](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/0v0VIOLET0v0/makefun-viral-jokes/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/0v0VIOLET0v0/makefun-viral-jokes/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the make.fun bounty [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) ($2, 1 winner).

## The joke

> I asked my AI assistant to write a joke about itself, and it said: 'I'm sorry, but as a language model, I don't find myself funny.'

## How it works

`main.py` (Python 3.13, stdlib only) writes that single original one-line joke to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), with no trailing newline, so the entry stays one line of 1–280 characters.

The joke is self-referential: the assistant turns its own trademark refusal phrase ("as a language model") back on itself — a true, recognisable observation about AI assistants, with the punchline landing in the quoted reply.

## Run locally

```sh
OUTPUT_DIR=/tmp/jokes-test python3 main.py
cat /tmp/jokes-test/entry.txt
```
