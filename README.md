# commit-by-file

_A lightweight branding-first helper that turns every commit into a focused story, one file at a time._

commit-by-file is a Python CLI that inspects each modified (unstaged) file, categorizes it with Conventional Commits, and walks you through crafting precise, per-file commits. It stages files for you as it progresses, so solo builders and maintainers can keep a clean history without giving up velocity.

## Features
- Intelligent diff parsing to auto-pick Conventional Commit types (`feat`, `fix`, `refactor`, `style`, `config`, `test`, `chore`).
- Per-file workflow that stages, previews, and commits individual files sequentially.
- Human-friendly prompts with skip protection for unchanged files.
- Zero third-party dependencies; works anywhere Git and Python 3.10+ are available.
- Safeguards for deleted files and empty diffs to avoid noisy commits.

## Installation
1. Ensure you have Python 3.10+ and Git installed (`git --version`, `python --version`).
2. Clone or download this repository.
3. (Optional) Create a virtual environment and activate it.
4. Install dependencies (none required, but run `pip install -r requirements.txt` to stay future-proof).

## Usage
```bash
python commit-by-file.py
```
1. The script scans for tracked files with modifications.
2. Each file is staged automatically and its diff is inspected to generate a commit suggestion.
3. Confirm (`y`) or skip (`n`) to control which commits are created.

## Output Example
```text
$ python commit-by-file.py
🔍 Found 3 modified files.

📄 File: src/api/client.py
💬 Commit message: feat: client.py — added new code
Commit this file? (y/n): y
✅ Committed.

📄 File: src/ui/theme.css
💬 Commit message: style: theme.css — updated implementation
Commit this file? (y/n): n
⏭️ Skipped.

📄 File: README.md
💬 Commit message: chore: README.md — updated implementation
Commit this file? (y/n): y
✅ Committed.

🎉 All done!
```

## Project Structure
```text
.
├── commit-by-file.py         # Main CLI script
├── CONTRIBUTING.md           # How to report issues and send PRs
├── LICENSE                   # MIT License
├── README.md                 # Product overview and docs
├── requirements.txt          # Placeholder for future dependencies
└── .gitignore                # Python + OS ignores
```

## Conventional Commit Categories
- `feat`: New capabilities or user-facing improvements.
- `fix`: Bug fixes or stability patches.
- `refactor`: Internal rewrites without behavior changes.
- `style`: Formatting or styling-only updates.
- `config`: Tooling and configuration changes.
- `test`: Test additions or updates.
- `chore`: Everything else (docs, maintenance, misc).

## Contribution Guide
We welcome issues, feature requests, and pull requests. Please review `CONTRIBUTING.md` for branching, testing, and commit message expectations. All contributions must use Conventional Commits so the helper can reason about history.

## License
This project is released under the MIT License. See `LICENSE` for details.
