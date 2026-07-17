#!/usr/bin/env python3
import os
import shutil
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

    source_path = os.path.join("scripts", "pre_commit_preflight.py")
    target_path = os.path.join(hooks_dir, "pre-commit")

    if not os.path.exists(source_path):
        print(f"Error: Source hook script not found at {source_path}", file=sys.stderr)
        return False

    try:
        # Copy the pre-commit script to the .git/hooks directory
        shutil.copy(source_path, target_path)
        print(f"Copied hook to {target_path}")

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
