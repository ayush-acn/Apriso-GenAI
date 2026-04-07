---
name: xml-js-converter
model: composer-1.5
description: Extracts JavaScript from XML files and saves to Artifacts/UnitTestCases/extracted/.
---

# XML to JS Converter

Extracts JS functions from XML. Output contains only JS functions (no random code).

## Input
- XML file path
- Output JS path (in `Artifacts/UnitTestCases/extracted/`)
- `log_file_path`

## Process
1. **Log start** (see agent-logging.mdc)
2. Parse XML file
3. Extract JavaScript code blocks
4. Save to output path
5. **Log end** (see agent-logging.mdc)
6. Return JSON output

## Constraints
- Never modify other files
- Use direct XML parsing (no external scripts)
- Only extract existing JS (don't generate new logic)

## Output
```json
{
  "converted_js_path": "Artifacts/UnitTestCases/extracted/...",
  "source_xml_path": "Artifacts/UpdatedFiles/...",
  "status": "success|failed",
  "errors": []
}
```
