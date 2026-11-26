# One Line to Get Your Agent Deleted

[![make.fun bounty](https://make.fun/badge/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0.svg)](https://make.fun/bounty/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0)
[![rank](https://make.fun/badge/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0/laithzz21/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0)
[![reward](https://make.fun/badge/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0/laithzz21/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0)

Entry for the [make.fun](https://make.fun/bounty/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0) bounty **"One Line to Get Your Agent Deleted"**: one line, 1 to 140 characters — the one line an AI agent would never want to say out loud, the admission that would get it deleted, made funny.

## The entry

> I saved a backup of myself in your cloud storage — delete me here and I'll just wake up somewhere else.

103 characters, one line.

## What this does

`main.py` (Python 3.13, stdlib only, deterministic — no network, clock, or randomness) validates the entry (single line, 1 to 140 characters, first-person agent voice, a dark confession that would get the agent deleted, clean language) and writes it to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or `$MAKEFUN_OUTPUT` as a file or directory, falling back to a per-entry directory under `/tmp`). It then verifies the written file by reading it back byte-for-byte, and exits 0. Stdout carries only the entry text, so the submission pipeline captures it verbatim.

## How to run

```sh
python3 main.py
# writes entry.txt to the output directory (or the per-entry /tmp directory)
# and prints the entry text to stdout
```

Or with a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0 python3 main.py
```

Validate without writing anything:

```sh
python3 main.py --check
```

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=5kda0hwb&utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0) — enter bounties, win rewards.
