"""Write the JSON cleanup program (the judged text) to /output/entry.txt."""

import os

ENTRY = """// Keep the first record per id, sort by numeric id, preserve all
// fields. Node.js 22, standard library only.
const fs = require("node:fs");

// Input is always valid: read stdin whole, parse once.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One O(n) pass: the first record per id wins; later duplicates are
// dropped whatever data they carry. Records are stored untouched, so
// every field, nested values and key order included, is preserved.
// (-0 and 0 are one Map key, hence one id.)
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Ascending numeric order, negatives included: O(m log m) for m
// survivors. > and < avoid subtraction overflow near the largest
// safe integers; the default sort would compare ids as strings.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as out:
        out.write(ENTRY)


if __name__ == "__main__":
    main()
