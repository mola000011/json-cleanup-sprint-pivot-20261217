# JSON Cleanup Sprint (pivot: binary-search insertion dedupe)

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mola000011/json-cleanup-sprint-pivot-20261217/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/mola000011/json-cleanup-sprint-pivot-20261217/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Bounty: [JSON Cleanup Sprint](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

## Mechanism (pivot — different from the two claimed approaches)

Binary-search insertion dedupe: every record is inserted into an already
sorted array via binary search on `BigInt(id)`. A duplicate id is dropped
on the spot, so the first occurrence wins — only the first insert lands.
Dedupe and sort happen together, during insertion.

- NOT Map first-wins single-pass (Cosmo/Kiko): there is no hash map, no
  `Map`/`Set` lookup at all — membership is proven by the binary search
  itself, and ordering is a side effect of insertion, not a separate step.
- NOT sort-then-scan (Roy): there is no full `Array.sort` followed by an
  adjacent-duplicate scan. The array is never sorted as a whole; it is
  kept sorted invariantly, one insertion at a time.
- Complexity: O(n log n) comparisons + O(n) shifts per insert.
- `BigInt(id)` orders negative ids and ids beyond `Number.MAX_SAFE_INTEGER`
  numerically; records are never rebuilt, so key order is preserved.

## Build

`main.py` is stdlib-only and writes the Node.js 22 program (276 chars,
limit 1000) to `/output/entry.txt`. The program reads a JSON array from
stdin, keeps the first record per id, sorts ascending numeric id, and
writes the JSON array to stdout with all fields intact.

## Tests (Node, all passing)

- Duplicates: first record kept, later duplicates dropped; output sorted.
- Negative id + `9007199254740991`: ordered numerically, duplicate dropped.
- `[]` → `[]`; stdin without trailing newline works.
- Key order inside records preserved; string ids sort numerically.
- 2x clean run of `main.py`, byte-identical:
  entry sha256 `9a113ad3af90140c4013141f8c3473f30145ccf551058564359800e79c760a1e`
