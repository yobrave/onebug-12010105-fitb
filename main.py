from pathlib import Path
import json
import os
import hashlib

SLIP_LIMIT = 80

here = Path(__file__).resolve().parent
line = (here / "entry.txt").read_text(encoding="utf-8").strip()

if not line:
    raise SystemExit("empty fortune refused")

assert len(line) <= SLIP_LIMIT, "fortune exceeds the paper slip"

seal = hashlib.sha256(line.encode("utf-8")).hexdigest()[:12]
slip_ok = line.isprintable() and len(line) <= SLIP_LIMIT

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_bytes(line.encode("utf-8"))

print(json.dumps({"seal": seal, "chars": len(line), "words": len(line.split()), "slip_ok": slip_ok}))
