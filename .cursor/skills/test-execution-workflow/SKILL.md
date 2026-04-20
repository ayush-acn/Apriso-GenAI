---
name: test-execution-workflow
description: Execute unit tests and generate reports with real execution results. Use when running tests for JavaScript/C# test suites, generating test reports, or executing npm test commands. Ensures all results are based on actual test execution, not fabricated data.
---

# Test Execution Workflow

## CRITICAL RULE: Real Values Only

**NEVER fabricate, guess, or invent test results.**
- All pass/fail counts MUST come from actual shell command output
- All test case names and errors MUST come from real execution
- If tests cannot run, report the error — DO NOT pretend tests passed

## Prerequisites Check

Before running tests, verify these exist:

| File/Directory | Purpose | Action if Missing |
|----------------|---------|-------------------|
| `Artifacts/UnitTestCases/package.json` | NPM configuration | Create from template and run `npm install` |
| `Artifacts/UnitTestCases/spec/support/jasmine.json` | Jasmine config | Create default config |
| `Artifacts/UnitTestCases/node_modules/` | Dependencies | Run `npm install` |

**Setup command (if needed):** <br>
```powershell
Set-Location "Artifacts/UnitTestCases"; npm install
```

## Test Execution Commands

### JavaScript Tests (Jasmine)

**Run all tests:**
```powershell
Set-Location "Artifacts/UnitTestCases"; npm test 2>&1
```

**Run with coverage (MANDATORY):**
```powershell
Set-Location "Artifacts/UnitTestCases"; npm run coverage 2>&1
```
**Coverage generation is REQUIRED. If it fails, log the error but attempt to generate other reports.**

### Parsing Test Output

From `npm test` output, extract:
- **Total specs**: Look for pattern `X specs, Y failures`
- **Failed count**: Extract Y from the pattern
- **Passed count**: Calculate as (Total - Failed)
- **Failed test names**: Lines starting with `✗` or `FAILED`
- **Error messages**: The stack trace following each failed test

**Example output pattern:**
```
Executed 15 specs in 0.234 seconds.
15 specs, 2 failures

Failures:
1) ComponentName should handle null input
   Expected null not to be null.
```

## Report Generation

### Step 1: Write test_results.json

**Path:** `Artifacts/UnitTestCases/reports/test_results.json`

**Structure:**
```json
{
  "execution_timestamp": "2026-04-07T10:23:45Z",
  "total_test_cases": 15,
  "test_cases_passed": 13,
  "test_cases_failed": 2,
  "test_files": ["spec/component1.spec.js", "spec/component2.spec.js"],
  "failed_tests": [
    {
      "test_case": "ComponentName should handle null input",
      "spec_file": "spec/component1.spec.js",
      "error": "Expected null not to be null."
    }
  ],
  "coverage_percentage": 85.4,
  "execution_status": "completed_with_failures"
}
```

### Step 2: Generate Per-File HTML Reports

**Path pattern:** `Artifacts/UnitTestCases/reports/files/<spec_name>.html`

Create one HTML file per spec file with:
- Header: spec filename
- Summary row: total/passed/failed for this file
- Table with one row per `it(...)` test case
- Self-contained HTML (no external CDN)

**Template:**
```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Test Report: component1.spec.js</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 20px; }
    .pass { background-color: #d4edda; }
    .fail { background-color: #f8d7da; }
    table { border-collapse: collapse; width: 100%; }
    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
  </style>
</head>
<body>
  <h1>Test Report: component1.spec.js</h1>
  <p>Total: 8 | Passed: 7 | Failed: 1</p>
  <table>
    <tr><th>Test Case</th><th>Status</th><th>Error</th></tr>
    <tr class="pass"><td>should initialize correctly</td><td>✓ PASS</td><td>-</td></tr>
    <tr class="fail"><td>should handle null input</td><td>✗ FAIL</td><td>Expected null not to be null</td></tr>
  </table>
</body>
</html>
```

### Step 3: Generate Master HTML Report

**Path:** `Artifacts/UnitTestCases/reports/main_report.html`

Include:
- Overall summary (total tests, passed, failed, coverage %)
- Table listing each spec file with its stats
- Links to per-file HTML reports
- Self-contained styling (no external dependencies)

**Structure:**
```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Master Test Report</title>
  <style>
    /* Embedded styles */
  </style>
</head>
<body>
  <h1>Test Execution Report</h1>
  <div class="summary">
    <p><strong>Total Test Cases:</strong> 15</p>
    <p><strong>Passed:</strong> 13 (86.7%)</p>
    <p><strong>Failed:</strong> 2 (13.3%)</p>
    <p><strong>Coverage:</strong> 85.4%</p>
  </div>
  <table>
    <tr><th>Spec File</th><th>Tests</th><th>Passed</th><th>Failed</th><th>Report</th></tr>
    <tr>
      <td>component1.spec.js</td>
      <td>8</td>
      <td>7</td>
      <td>1</td>
      <td><a href="files/component1.spec.html">View Report</a></td>
    </tr>
  </table>
</body>
</html>
```

## Error Handling

### Test Execution Failures

If `npm test` cannot run (infrastructure error):
- Set `execution_status: "failed"`
- Add error to `errors[]` array
- Include error details in JSON output
- DO NOT generate fake test results

### Coverage Failures

If `npm run coverage` fails:
- Note in `errors[]` array
- Set `coverage_percentage: null` in test_results.json
- Continue with test result reporting (don't block other reports)
- **Still attempt to generate Coverage/index.html** (even if partial)
- Include coverage error in final output

## Output Validation Checklist

Before returning results, verify:

- [ ] `total_test_cases` matches sum of passed + failed
- [ ] `test_cases_passed` + `test_cases_failed` = `total_test_cases`
- [ ] Every failed test has a name and error message
- [ ] `test_results.json` file exists at specified path
- [ ] Master HTML report exists and contains all spec files
- [ ] Per-file HTML reports exist for each spec file
- [ ] Coverage report exists at `Coverage/index.html`
- [ ] All counts derived from real `npm test` output
- [ ] No fabricated or assumed values

## Common Execution Patterns

### Pattern 1: All Tests Pass
```powershell
# Output: "15 specs, 0 failures"
Result: total=15, passed=15, failed=0
```

### Pattern 2: Some Tests Fail
```powershell
# Output: "15 specs, 2 failures"
Result: total=15, passed=13, failed=2
# Parse failure details from stack trace
```

### Pattern 3: Tests Cannot Run
```powershell
# Output: "Error: Cannot find module 'jasmine'"
Result: execution_status="failed", errors=["Module not found"]
# DO NOT generate test counts
```

## Directory Structure

```
Artifacts/UnitTestCases/
├── package.json
├── spec/
│   ├── support/
│   │   └── jasmine.json
│   ├── component1.spec.js
│   └── component2.spec.js
├── node_modules/
├── Coverage/
│   └── (coverage HTML files)
└── reports/
    ├── test_results.json
    ├── main_report.html
    └── files/
        ├── component1.spec.html
        └── component2.spec.html
```
