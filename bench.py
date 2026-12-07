import os
import random
import time

import dedupe

LIMIT_SECONDS = 0.2
random.seed(1)
DATA = random.sample(range(1_000_000), 15_000)


def timed(func):
    start = time.perf_counter()
    func(list(DATA))
    return time.perf_counter() - start


rows = [("shipped", timed(dedupe.dedupe))]
rows += [(name, timed(func)) for name, func in dedupe.CANDIDATES.items()]

lines = ["| implementation | seconds |", "|---|---|"]
lines += [f"| {name} | {seconds:.4f} |" for name, seconds in rows]
report = "\n".join(lines)
print(report)

summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a") as f:
        f.write(report + "\n")

if rows[0][1] > LIMIT_SECONDS:
    raise SystemExit(
        f"shipped dedupe took {rows[0][1]:.3f}s, limit is {LIMIT_SECONDS}s"
    )
