import json
import os
from pathlib import Path


class Verdict:
    runner = "fortune-slip-chain"
    stamp = "r422fitb"

    def __init__(self, root):
        self.root = root
        self.raw = b""

    def load(self):
        self.raw = (self.root / "entry.txt").read_bytes()
        return self

    def keep(self):
        home = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        home.mkdir(parents=True, exist_ok=True)
        (home / "entry.txt").write_bytes(self.raw)
        return self

    def report(self):
        return {"ok": len(self.raw) > 0, "chars": len(self.raw.decode("utf-8")), "runner": self.runner, "stamp": self.stamp}


def main():
    v = Verdict(Path(__file__).resolve().parent).load().keep()
    print(json.dumps(v.report()))


main()
