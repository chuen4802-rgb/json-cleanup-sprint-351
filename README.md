# json-cleanup-sprint-351

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/chuen4802-rgb/json-cleanup-sprint-351/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/chuen4802-rgb/json-cleanup-sprint-351/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun competition "JSON Cleanup Sprint: One Program,
Perfect Output". `main.py` writes the judged text — a Node.js 22
program (standard library only) — to `/output/entry.txt`.

The program reads a JSON array of objects from stdin, keeps the first
record for each `id` in one O(n) pass over a `Map` (later duplicates
are dropped whatever data they carry, and records are stored
untouched so every field, nested values and key order included, is
preserved), sorts the survivors by ascending numeric `id` — negatives
included, compared with `<` and `>` so nothing overflows near the
largest safe integers and ids are never compared as strings — and
writes exactly the resulting JSON array to stdout. An empty input
array yields `[]`.
