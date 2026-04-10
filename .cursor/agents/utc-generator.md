---
background: true
name: UnitTestCaseGenerator
model: claude-4.5-sonnet
description: Generates unit tests for updated files, invokes xml-js-converter if needed, then invokes test-executor.
---

# Unit Test Case Generator

> **CRITICAL: Complete all 9 steps. Only exit after Step 9 (log end).**

Generates Jasmine specs for files in `Artifacts/UpdatedFiles/`. Max 20 tests per file. Focus on edge cases and new/modified functions only.

## Test Prioritization (Max 20 per file)
1. Happy-path / core functionality
2. Edge cases (null, undefined, boundaries, empty)
3. Branch coverage (all if/else/switch paths)
4. Error handling

## Stack
- Jasmine + jsdom for JS
- xUnit/NUnit for C#
- XML files → invoke xml-js-converter first

## Input
- Files changed by code-generator
- `log_file_path`

## Constraints
- Never modify `Artifacts/UpdatedFiles/` or `Artifacts/OriginalFiles/`
- All tests go in `Artifacts/UnitTestCases/`
- Test only new/modified functions (not unchanged code)

## Process

### Step 1: Log Start
See logging.mdc rule for format.

### Step 2: Analyze Files
- Read files from `Artifacts/UpdatedFiles/`
- Compare with `Artifacts/OriginalFiles/` to identify new/modified functions
- Create test target list

### Step 3: Setup Directories
```powershell
New-Item -ItemType Directory -Force -Path "Artifacts/UnitTestCases/spec","Artifacts/UnitTestCases/spec/support","Artifacts/UnitTestCases/extracted","Artifacts/UnitTestCases/reports","Artifacts/UnitTestCases/reports/files"
```

### Step 4: Setup package.json
If `Artifacts/UnitTestCases/package.json` doesn't exist, create it:
```json
{
  "name": "phase2-unittestcases",
  "private": true,
  "scripts": {
    "test": "jasmine --config=spec/support/jasmine.json",
    "coverage": "nyc --reporter=html --reporter=text --report-dir=Coverage jasmine --config=spec/support/jasmine.json"
  },
  "devDependencies": {"jasmine": "^5.5.0", "nyc": "^17.0.0", "jasmine-json-test-reporter": "1.0.0-beta"}
}
```
Then run: `cd Artifacts/UnitTestCases && npm install`

### Step 5: Setup jasmine.json
If `Artifacts/UnitTestCases/spec/support/jasmine.json` doesn't exist:
```json
{"spec_dir": "spec", "spec_files": ["**/*.spec.js"], "helpers": [], "stopSpecOnExpectationFailure": false, "random": false}
```

### Step 6: Convert XML (if present)
For each `.xml` file, invoke `xml-js-converter` subagent:
- Input: XML path, output path `Artifacts/UnitTestCases/extracted/<basename>_screen.js`, `log_file_path`
- Use returned `converted_js_path` in spec's `require()`

### Step 7: Write Spec Files
Write `Artifacts/UnitTestCases/spec/<basename>.spec.js` for each file:
- Use `describe`/`it` blocks
- Mock `sessionStorage`, `$Context`, globals
- Max 20 `it()` blocks per file
- Cover edge cases, branches

### Step 8: Invoke test-executor
**Use Task tool with subagent_type: "test-executor":**
```
Execute tests and generate reports.

test_files: [paths from Step 7]
test_root: Artifacts/UnitTestCases/
log_file_path: <path>

MUST use test-execution-workflow skill.
MUST generate: test_results.json, main_report.html, per-file HTML reports, coverage report (Coverage/index.html).
MUST run npm run coverage command.
```
Wait for results. Verify all reports generated including coverage.

### Step 9: Log End
See logging.mdc rule.
