---
status: APPROVED
tier: 2
touch:
  - +src/sandbox_python_test/core/slugify.py
  - src/sandbox_python_test/core/__init__.py
  - +tests/test_slugify.py
  - docs/FEATURE_MAP.md
---

# Spec: Slugify utility

## 1. Scope / Out of scope

**In scope:** Pure-domain `slugify()` function in `sandbox_python_test.core.slugify`, re-exported from `sandbox_python_test.core`, unit tests in `tests/test_slugify.py`, and feature status entry in `docs/FEATURE_MAP.md`.

**Out of scope:** CLI/UI wrappers, persistence, third-party dependencies, transliteration beyond NFKD + Vietnamese `đ`/`Đ`.

## 2. Data contracts

- Module: `src/sandbox_python_test/core/slugify.py` (stdlib only: `re`, `unicodedata`).
- Signature:
  ```python
  def slugify(
      text: str,
      *,
      separator: str = "-",
      max_length: int | None = None,
  ) -> str:
  ```
- Re-export: `src/sandbox_python_test/core/__init__.py` exports `slugify` in `__all__ = ["slugify"]`.
- Validation rules (checked before normalization):
  - `separator` must satisfy `len(separator) == 1 and separator.isascii() and not separator.isalnum()`; otherwise raise `ValueError("separator must be a single non-alphanumeric ASCII character")`.
  - If `max_length is not None` and `max_length < 1`: raise `ValueError("max_length must be >= 1")`.
- Normalization rules:
  1. Replace `"đ"` and `"Đ"` with `"d"`.
  2. Apply `unicodedata.normalize("NFKD", ...)` and strip non-ASCII bytes (`encode("ascii", "ignore").decode("ascii")`).
  3. Convert to lowercase.
  4. Replace any contiguous run of characters outside `[a-z0-9]` with `separator`.
  5. Strip leading and trailing `separator`.
  6. If `max_length is not None` and `len(slug) > max_length`, slice to `slug[:max_length]` and strip trailing `separator`.
- Feature map update: add row `| Slugify | docs/specs/slugify.md | active | Pure-domain text slugifier in core |` to `docs/FEATURE_MAP.md`.

## 3. Edge cases

- Empty string `""` or whitespace/punctuation-only input `"  ---!!!  "` returns `""`.
- Accented and Vietnamese text: `"Café & Tiếng Việt: Đồng Nai!"` -> `"cafe-tieng-viet-dong-nai"`.
- Custom separator: `slugify("Hello World", separator="_")` -> `"hello_world"`.
- Leading, trailing, and repeated punctuation: `"--Hello___World--"` -> `"hello-world"`.
- `max_length` truncation on a separator boundary strips trailing separator: `slugify("hello world", max_length=6)` -> `"hello"` (never `"hello-"`).
- Invalid `separator` (`""`, `"--"`, `"a"`, `"1"`, `"—"` non-ASCII) raises `ValueError`.
- Invalid `max_length` (`0`, `-5`) raises `ValueError`.

## 4. File Touch Map

See front-matter `touch`.

## 5. Acceptance criteria

- **Given** accented/Vietnamese text `"Café & Tiếng Việt: Đồng Nai!"`, **when** `slugify()` runs with defaults, **then** it returns `"cafe-tieng-viet-dong-nai"`.
- **Given** `"hello world"` and `max_length=6`, **when** `slugify()` runs, **then** it returns `"hello"` with no trailing separator.
- **Given** invalid `separator` or `max_length < 1`, **when** `slugify()` runs, **then** it raises `ValueError`.
- **Given** the implementation and tests, **when** `ai-guard verify` runs, **then** `ruff`, `pyright`, `pytest`, `import-linter`, `spec_gate`, and guardrails all pass and `.verify/REPORT.md` matches the working tree.

## 6. Atomic TDD steps

1. Create `tests/test_slugify.py` with failing tests covering ASCII, Unicode/Vietnamese, custom separator, `max_length` boundary truncation, empty/punctuation inputs, and `ValueError` validation.
2. Implement `slugify` in `src/sandbox_python_test/core/slugify.py` and re-export it from `src/sandbox_python_test/core/__init__.py`.
3. Add the `Slugify` row to `docs/FEATURE_MAP.md`.
4. Run `ai-guard verify` until all checks are green and `.verify/REPORT.md` is current.
5. Run `ai-guard task review` to generate `.verify/REVIEW_BUNDLE.md` and enter `review` phase.
