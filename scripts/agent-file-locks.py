#!/usr/bin/env python3
import os
import shutil
import subprocess
import sys

COMMAND = ["locks"]

entry = os.environ.get("GUARDEX_CLI_ENTRY")
if entry:
    node_bin = os.environ.get("GUARDEX_NODE_BIN") or shutil.which("node") or "node"
    raise SystemExit(subprocess.call([node_bin, entry, *COMMAND, *sys.argv[1:]]))
cli = os.environ.get("GUARDEX_CLI_BIN") or shutil.which("gx") or shutil.which("gitguardex")
if not cli:
    sys.stderr.write("[gitguardex-shim] Missing gx CLI in PATH.\n")
    raise SystemExit(1)
raise SystemExit(subprocess.call([cli, *COMMAND, *sys.argv[1:]]))
