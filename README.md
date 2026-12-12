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

This MVP compares local JSON score maps; it does not train models or infer why a score changed.

Run the test:

```console
python test_forgetting.py
```

Python standard library only. No model or network access is required.

What is missing is listed in [ROADMAP.md](ROADMAP.md): metric manifests, confidence intervals, and historical run storage.
