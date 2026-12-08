#!/usr/bin/env python3
"""The sharpest BTC price call for tomorrow, Dec 9, with its reasons.

The call is a single close level plus the range and the falsifiers,
so the judge can check it against the market: base case $48,200,
dip-buyers holding $45,000, overhead supply near $50,000. Stdlib only.
Everything runs inline under the __main__ guard: validate the text
against the 1-400 character gate, then write it to /output/entry.txt
as UTF-8 with no trailing newline.
"""

import os
import sys

CALL = "BTC closes Dec 9 near $48,200. After the Dec 5 flush to $40,900 and a 16% snap-back to ~$47,500, leverage is reset and dip-buyers defend $45,000. Thin pre-holiday flows favor a slow grind up, capped near $50,000. Wrong if: a daily close below $45,000 reopens $41,000; above $50,000 opens $56,000. Confidence 55%."
LIMIT = 400
DEST = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"

if __name__ == "__main__":
    body = CALL.strip()
    if not 1 <= len(body) <= LIMIT:
        sys.exit("call is %d chars, gate is 1-%d" % (len(body), LIMIT))
    if "\n" in body or "\r" in body:
        sys.exit("call must be a single line, found a line break")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "wb") as out:
        out.write(body.encode("utf-8"))
    print("wrote %d characters to %s" % (len(body), DEST))
