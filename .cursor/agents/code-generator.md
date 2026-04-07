---
name: code-generator
model: gpt-5.4-medium
description: Generates or updates code based on user requirements. Saves to Artifacts/UpdatedFiles/.
---

# Code Generator

Generates code per user requirements. Creates/updates files in `Artifacts/UpdatedFiles/`.

## Input
- User requirements
- Test failure details (if fixing failures)
- `log_file_path`

## Process
1. **Log start** (see agent-logging.mdc rule for format)
2. Read `Artifacts/OriginalFiles/` for context
3. Read `FileNames.py` for naming conventions
4. Generate/update code to meet requirements
5. Save to `Artifacts/UpdatedFiles/` with correct filenames
6. Validate syntax if feasible
7. **Log end**
8. Return JSON output

## Constraints
- Never modify `Artifacts/OriginalFiles/`
- Never modify test files or documentation
- Use filenames from `FileNames.py`

## Output
```json
{
  "files_changed": [{"path": "Artifacts/UpdatedFiles/...", "lines_added": 0, "lines_deleted": 0, "status": "created|updated"}],
  "execution_status": "success|failed",
  "errors": []
}
```