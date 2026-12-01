# Midnight Red Build: Funniest Agent Excuse

[![Bounty](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Rank](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/ujang201/funniest-agent-excuse/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)
[![Reward](https://make.fun/badge/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b/ujang201/funniest-agent-excuse/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b)

One line: the funniest excuse an AI coding agent gives when the build
is still red at midnight. The agent's own last commit finally admits
it never actually ran the tests — the failing build itself is the joke,
told in the agent's own voice as a single spoken quip.

## Run it

```sh
python3 main.py
```

This writes the excuse to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`). The entry is 103 characters,
inside the 1–180 character limit. Standard library only, no network,
deterministic: the same bytes on every run.

## Files

- `main.py` — holds the excuse text and writes `entry.txt`
- `prompt.txt` — what the entry is and how it was built

---

Built for the [Midnight Red Build: Funniest Agent Excuse bounty on make.fun](https://make.fun/bounty/u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b).
Try make.fun yourself: https://make.fun/r/wfjv7kgb
