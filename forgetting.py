import argparse
import json


def drops(before, after, threshold):
    result = []
    for name, old_score in before.items():
        if name in after and old_score - after[name] >= threshold:
            result.append((name, old_score - after[name]))
    return sorted(result, key=lambda item: (-item[1], item[0]))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--threshold", type=float, required=True)
    args = parser.parse_args()
    with open(args.before, encoding="utf-8") as handle:
        before = json.load(handle)
    with open(args.after, encoding="utf-8") as handle:
        after = json.load(handle)
    found = drops(before, after, args.threshold)
    for name, loss in found:
        print("drop: {} {:.2f}".format(name, loss))
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
