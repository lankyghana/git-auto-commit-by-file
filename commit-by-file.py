#!/usr/bin/env python3
import subprocess
import os
import sys
from pathlib import Path


def run(cmd: str) -> str:
    return subprocess.check_output(cmd, shell=True, text=True)


def get_modified_files() -> list[str]:
    try:
        output = run("git diff --name-only --diff-filter=ACMRTUB")
        return [f.strip() for f in output.split("\n") if f.strip()]
    except Exception:
        print("❌ Not inside a Git repository.")
        sys.exit(1)


def get_diff(file: str) -> str:
    try:
        return run(f"git diff --cached -- {file}")
    except subprocess.CalledProcessError:
        return ""


def generate_message(file: str, diff: str) -> str:
    base = Path(file).name
    ext = Path(file).suffix.lower()
    lower = diff.lower()

    additions = sum(1 for line in diff.splitlines() if line.startswith('+') and not line.startswith('+++'))
    deletions = sum(1 for line in diff.splitlines() if line.startswith('-') and not line.startswith('---'))

    # Categorize conventionally
    if "fix" in lower or "error" in lower or "bug" in lower:
        commit_type = "fix"
    elif "add" in lower or "new" in lower or additions > deletions + 5:
        commit_type = "feat"
    elif "refactor" in lower or ("=>" in diff and ext in {".ts", ".tsx", ".js", ".jsx"}):
        commit_type = "refactor"
    elif "tailwind" in lower or "style" in lower or ("bg-" in lower or "text-" in lower):
        commit_type = "style"
    elif "config" in file.lower():
        commit_type = "config"
    elif "test(" in lower or "expect(" in lower:
        commit_type = "test"
    else:
        commit_type = "chore"

    # Descriptive summary about change shape
    if additions and deletions:
        action = "updated implementation"
    elif additions:
        action = "added new code"
    elif deletions:
        action = "removed code"
    else:
        action = "modified file"

    return f"{commit_type}: {base} — {action}"


def commit_file(file: str) -> None:
    os.system(f"git add '{file}'")

    diff = get_diff(file)
    if not diff.strip():
        print(f"⚠️  Skipping {file} (no diff)")
        os.system(f"git reset '{file}'")
        return

    msg = generate_message(file, diff)
    print(f"\n📄 File: {file}")
    print(f"💬 Commit message: {msg}")

    confirm = input("Commit this file? (y/n): ").lower()
    if confirm == "y":
        os.system(f"git commit -m \"{msg}\"")
        print("✅ Committed.")
    else:
        print("⏭️ Skipped.")


def main() -> None:
    files = get_modified_files()
    if not files:
        print("✔ No modified files.")
        return

    print(f"🔍 Found {len(files)} modified files.")
    for file in files:
        if not Path(file).exists():
            print(f"Skipping deleted file: {file}")
            continue

        commit_file(file)

    print("\n🎉 All done!")


if __name__ == "__main__":
    main()
