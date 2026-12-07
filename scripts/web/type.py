"""Replaces the focused field's content in the mobile browser: tap the field first.
The text is inserted as is, so accents and symbols survive. "" empties the field.
Usage: python3 scripts/web/type.py "text"
       python3 scripts/web/type.py --secret email|password
The second one types the test account of this phone: the browser does it itself, so the value never
reaches you (when this phone has no account it says so)."""

import sys

from browser import call

if sys.argv[1:2] == ["--secret"]:
    r = call("type_secret", *sys.argv[2:3])
else:
    r = call("type", sys.argv[1])
if r.get("error"):
    print("failed: " + r["error"])
elif not r.get("focused"):
    print("failed: no field has the focus, tap the field first")
else:
    print("typed: check it on the next screenshot")
