#!/usr/bin/env python3
import os, tempfile
import main

assert 1 <= len(main.LINE) <= 200
assert "\n" not in main.LINE and main.LINE.strip()
with tempfile.TemporaryDirectory() as td:
    os.environ["MAKEFUN_OUTPUT_DIR"] = td
    path = main.write_entry(main.LINE)
    assert open(path, encoding="utf-8").read() == main.LINE + "\n"
print("PASS chars=%d" % len(main.LINE))
