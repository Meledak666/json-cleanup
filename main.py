"""Write the Node.js JSON cleanup program to /output/entry.txt."""

import os

ENTRY_TEXT = """// Keep the first record per id, sorted by ascending numeric id.
const { readFileSync } = require("node:fs");

const input = readFileSync(0, "utf8").trim();
const records = input ? JSON.parse(input) : [];

const seenIds = new Set();
const uniqueRecords = [];

// One pass: an id is recorded only when its first record is kept,
// so later duplicates are dropped; records stay whole, fields intact.
for (const record of records) {
  if (!seenIds.has(record.id)) {
    seenIds.add(record.id);
    uniqueRecords.push(record);
  }
}

// Compare relationally, not by subtraction, so negative and large
// safe-integer ids order exactly by numeric value.
uniqueRecords.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));

process.stdout.write(JSON.stringify(uniqueRecords) + "\\n");
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
