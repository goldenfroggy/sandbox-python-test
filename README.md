# sandbox-python-test

Deterministic AI-assisted development workspace guarded by `ai-guard`.

## Setup

1. Install `ai-guard` globally:

   ```sh
   uv tool install "git+https://github.com/goldenfroggy/AI-guard@engine-v0.1#subdirectory=engine"
   ```
2. Sync project dependencies:

   ```sh
   uv sync
   ```

3. Verify git hooks and environment:

   ```sh
   ai-guard status
   ai-guard verify
   ```

## Daily workflow

- **Idle / human mode:** edit non-protected files, commit normally (`pre-commit` runs `ai-guard check --staged`).
- **Tier 1 (micro task):** `ai-guard task start --micro` → TDD + `ai-guard verify` → human reviews and commits → `ai-guard task done`.
- **Tier 2 (spec task):** write and approve `docs/specs/<feature>.md` → `ai-guard task start docs/specs/<feature>.md` → TDD + `ai-guard verify` → `ai-guard task review` → fresh reviewer writes `.verify/REVIEW.md` → human commits → `ai-guard task done`.
- **Protected config updates:** `ai-guard unlock` → edit → `ai-guard verify` → `git commit` → `ai-guard lock`.
- **Template updates:** `ai-guard unlock` → `copier update` → `ai-guard verify` → `git commit` → `ai-guard lock`.

## GitHub branch protection

Enable branch protection on `main` and mark `ai-guard / ai-guard` as a required status check.
