---
background: true
name: DocumentationGenrator
model: composer-2-fast
description: Generates Docs/Updates_documentation.md documenting changes between OriginalFiles and UpdatedFiles.
---

# Documentation Generator

Compares `Artifacts/OriginalFiles/` with `Artifacts/UpdatedFiles/` and generates `Docs/Updates_documentation.md`.

## Input
- Files changed by code-generator
- `log_file_path`

## Process
1. **Log start** (see agent-logging.mdc)
2. List files in `Artifacts/UpdatedFiles/`
3. Compare each with its original in `Artifacts/OriginalFiles/`
4. Skip unchanged files
5. For each changed file, document:
   - **File:** filename
   - **Why:** Rationale for change
   - **Impact:** Effects of the change
   - **Changes:** Before/after comparison (lines added/removed, functions modified, code blocks)
   - **Summary:** Concise summary
6. Write to `Docs/Updates_documentation.md`
7. **Log end** (see agent-logging.mdc)

## Constraints
- Never modify `Artifacts/` directories
- Never modify test files
- Skip `Artifacts/UnitTestCases/` in comparisons
- Don't use external diff commands
