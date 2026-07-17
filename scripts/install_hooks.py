#!/usr/bin/env python3
import os
import stat
import sys

def install_hook():
    # Make sure we are in a git repository
    if not os.path.exists(".git"):
        print("Error: .git directory not found. Please run this script from the root of your Git repository.", file=sys.stderr)
        return False

    hooks_dir = os.path.join(".git", "hooks")
    if not os.path.exists(hooks_dir):
        os.makedirs(hooks_dir)

    target_path = os.path.join(hooks_dir, "pre-commit")

    # Shell script wrapper that handles Windows python stubs and finds a working interpreter
    hook_content = """#!/bin/sh

# Find a working Python interpreter, ignoring the Windows Store stub that fails execution
if command -v python3 >/dev/null 2>&1 && python3 -c "import sys" >/dev/null 2>&1; then
  python3 scripts/pre_commit_preflight.py "$@"
elif command -v python >/dev/null 2>&1 && python -c "import sys" >/dev/null 2>&1; then
  python scripts/pre_commit_preflight.py "$@"
elif command -v py >/dev/null 2>&1 && py -c "import sys" >/dev/null 2>&1; then
  py scripts/pre_commit_preflight.py "$@"
else
  echo "Warning: No working Python interpreter found. Skipping Pre-Commit hook checks." >&2
  exit 0
fi
"""

    try:
        # Write the pre-commit wrapper script
        with open(target_path, "w", newline="\n", encoding="utf-8") as f:
            f.write(hook_content)
        print(f"Created hook wrapper at {target_path}")

        # Make it executable
        if os.name == 'posix':
            st = os.stat(target_path)
            os.chmod(target_path, st.st_mode | stat.S_IEXEC)
            print("Set executable permissions on hook script.")
        else:
            # On Windows, Git Bash honors executable permissions set via python chmod
            st = os.stat(target_path)
            os.chmod(target_path, st.st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

        print("\n" + "="*60)
        print("SUCCESS: Agentic Engineering Standards Pre-Commit Hook Installed!")
        print("="*60)
        print("Staged commits containing code modifications will now be verified")
        print("for a valid Pre-Flight checklist in task.md or preflight.md.")
        print("="*60 + "\n")
        return True

    except Exception as e:
        print(f"Error installing hook: {e}", file=sys.stderr)
        return False

if __name__ == "__main__":
    sys.exit(0 if install_hook() else 1)
