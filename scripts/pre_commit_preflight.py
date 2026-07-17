#!/usr/bin/env python3
import os
import sys
import subprocess

def get_staged_files():
    """Get list of files staged for commit."""
    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            capture_output=True,
            text=True,
            check=True
        )
        return [line.strip() for line in result.stdout.splitlines() if line.strip()]
    except subprocess.CalledProcessError as e:
        print(f"Error getting staged files: {e}", file=sys.stderr)
        sys.exit(1)

def has_code_changes(staged_files):
    """Check if any of the staged files are actual code changes (excluding doc/meta files)."""
    ignored_extensions = {".md", ".txt", ".gitignore", ".gitattributes", "LICENSE"}
    for file in staged_files:
        _, ext = os.path.splitext(file)
        # If the file is not in ignored extension and not inside a dot-folder (like .github)
        if ext not in ignored_extensions and not file.startswith("."):
            return True
    return False

def check_preflight_exists():
    """Check if task.md, preflight.md, or walkthrough.md exists and has the preflight tags."""
    preflight_files = ["task.md", "preflight.md", "walkthrough.md", "README.md"]
    preflight_keywords = [
        "TASK CLASS:",
        "VERIFICATION PLAN:",
        "ASSUMPTIONS:"
    ]
    
    # First check root directory of the repo
    for file_name in preflight_files:
        if os.path.exists(file_name):
            try:
                with open(file_name, "r", encoding="utf-8") as f:
                    content = f.read()
                # Check if all keywords exist in the file
                if all(keyword in content for keyword in preflight_keywords):
                    return True, file_name
            except Exception as e:
                print(f"Warning: could not read {file_name}: {e}", file=sys.stderr)
                
    return False, None

def main():
    staged_files = get_staged_files()
    if not staged_files:
        return 0

    # Only enforce preflight if there are actual code/logic changes
    if not has_code_changes(staged_files):
        return 0

    preflight_ok, detected_file = check_preflight_exists()
    if not preflight_ok:
        print("\n" + "="*70, file=sys.stderr)
        print("GIT COMMIT BLOCKED: Mandatory Pre-Flight Checklist Missing!", file=sys.stderr)
        print("="*70, file=sys.stderr)
        print("Your staged changes contain code modifications, which require a verified pre-flight check.", file=sys.stderr)
        print("Please ensure one of the following files exists in the root and contains your Pre-Flight metadata:", file=sys.stderr)
        print(" - task.md", file=sys.stderr)
        print(" - preflight.md", file=sys.stderr)
        print(" - walkthrough.md", file=sys.stderr)
        print("\nRequired Pre-Flight checklist template format:", file=sys.stderr)
        print("  TASK CLASS: ...", file=sys.stderr)
        print("  ASSUMPTIONS: ...", file=sys.stderr)
        print("  VERIFICATION PLAN: ...", file=sys.stderr)
        print("="*70 + "\n", file=sys.stderr)
        return 1

    print(f"Pre-Commit Check: Valid Pre-Flight verified in {detected_file}. Proceeding.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
