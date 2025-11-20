# Contributing to commit-by-file

Thanks for helping improve commit-by-file! This guide keeps reviews fast and history clean.

## Ground Rules
- Follow the MIT License and respect third-party copyrights.
- Discuss high-impact changes in an issue before opening a pull request.
- Write clear documentation and test any logic changes locally.

## Workflow
1. **Fork** the repository and create a feature branch: `git checkout -b feat/my-change`.
2. **Install** dependencies: `pip install -r requirements.txt`.
3. **Run** `python commit-by-file.py` on a test repo to validate your change.
4. **Commit** with Conventional Commits (e.g., `feat: add dry-run flag`).
5. **Open a PR** that describes the motivation, behavior, and testing performed.

## Commit Categories
Use the same categories the tool produces: `feat`, `fix`, `refactor`, `style`, `config`, `test`, `chore`.

## Reporting Issues
- Include OS, Python, and Git versions.
- Share reproduction steps or a minimal repo.
- Paste any relevant stack traces or console output.

We review contributions promptly—thank you for making commit-by-file better!
