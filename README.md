A model update can lower earlier evaluation scores while the new score still looks acceptable.

# catastrophic-forgetting-monitor

Run the local demo:

```console
python forgetting.py before.json after.json --threshold 0.10
```

Output from that run:

```text
drop: old 0.30
```

## How it works

Save evaluation scores in two JSON objects, one from before a change and one from after it. The monitor subtracts each matching new score from its earlier score, sorts the drops, and prints those at or above the threshold. It exits with status 1 when it finds a drop, giving you a short list of evaluations to investigate.

Run the test:

```console
python test_forgetting.py
```

Python standard library only. No model or network access is required.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
