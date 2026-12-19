"""Write the Node.js JSON-cleanup program for the make.fun bounty.

The judged text is the JavaScript source itself: it reads a JSON array
from stdin, keeps the first record for each id, sorts the survivors by
ascending numeric id, and writes them back out with every field intact.
"""

import os

PROGRAM = """// Keep the first record per id, then sort survivors by numeric id.
// A Map gives O(1) duplicate checks, so the first record seen for an
// id is the one that survives; every field is kept untouched because
// the original record objects are what get written back out.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }
  // Compare ids directly instead of subtracting: subtraction can lose
  // precision near the safe-integer limit, comparison never does.
  const sorted = [...firstById.values()].sort((a, b) =>
    a.id < b.id ? -1 : a.id > b.id ? 1 : 0
  );
  process.stdout.write(JSON.stringify(sorted));
});
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
