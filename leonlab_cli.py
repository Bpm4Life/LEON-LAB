import argparse
import json
from datasets import load, inspect, compare, eq_slots, SIZES

def main():
    p = argparse.ArgumentParser(description="Read-only MIB2 dataset diagnostics")
    subs = p.add_subparsers(dest="cmd", required=True)
    for name, paths in [("inspect",["file"]),("compare",["before","after"]),("eq",["sound","config"])]:
        sub = subs.add_parser(name)
        for path in paths:
            sub.add_argument(path)
        sub.add_argument("--hex", action="store_true", help="input is plain hex text")
        if name == "inspect":
            sub.add_argument("--kind", choices=SIZES)
    a = p.parse_args()
    try:
        if a.cmd == "inspect":
            result = inspect(load(a.file,a.hex),a.kind)
        elif a.cmd == "compare":
            result = compare(load(a.before,a.hex),load(a.after,a.hex))
        else:
            result = eq_slots(load(a.sound,a.hex),load(a.config,a.hex))
    except (OSError, ValueError) as e:
        p.exit(2, f"error: {e}\n")
    print(json.dumps(result, indent=2))
    return 1 if a.cmd == "inspect" and (not result["crc_valid"] or result["size_valid"] is False) else 0

if __name__ == "__main__":
    raise SystemExit(main())
