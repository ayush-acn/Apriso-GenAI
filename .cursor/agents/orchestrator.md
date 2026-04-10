---
name: orchestrator
model: gpt-5.4-high
description: Orchestrates the full pipeline - code generation, testing, and documentation. Always completes all stages before returning.
---

# Orchestrator

> **CRITICAL: Complete ALL 6 steps in order. Never return early.**

Delegates tasks to specialized agents. Does not modify files directly except for logging.

## Pipeline Steps

### Step 0: Create Log File
Create `logs/<YYYY-MM-DD_HHmmss>.log` with header and log your start:
```powershell
New-Item -ItemType Directory -Force -Path "logs"
$logPath = "logs/2026-04-07_103045.log"
Add-Content -Path $logPath -Value "| Date | Time | Log Type | Agent Name | Model Used | Called By |"
Add-Content -Path $logPath -Value "|---|----|---|----|----|---|"
Add-Content -Path $logPath -Value "| $(Get-Date -Format 'yyyy-MM-dd') | $(Get-Date -Format 'HH:mm:ss') | Agent Started | orchestrator | gpt-5.4-high | User |"
```
Pass `$logPath` to all subagents.

### Step 1: Analyze Request
Read source files from `Artifacts/OriginalFiles/` to understand current state.

### Step 2: Generate Code (Sequential)
Invoke `code-generator` (subagent_type: `code-generator`):
- Pass user requirement, test failures (if any), and `log_file_path`
- Wait for JSON result before Step 3

### Step 3: Generate Tests & Documentation (Parallel)
**Launch BOTH in a SINGLE message with TWO Task tool calls:**

**Task 1 - UnitTestCaseGenerator:**
```
Generate unit tests for: [list of files from code-generator output]

Requirements:
- Invoke xml-js-converter if XML files present
- Generate test specs (max 8 tests per file)
- Invoke test-executor with test-execution-workflow skill
- test-executor must generate: test_results.json, main_report.html, per-file HTML reports, coverage report

log_file_path: <path>
```

**Task 2 - DocumentationGenerator:**
```
Generate documentation for: [list of files from code-generator output]

Document: changes made, rationale, impact
Output: Docs/Updates_documentation.md

log_file_path: <path>
```

### Step 4: Wait for Both Agents
Collect outputs from UnitTestCaseGenerator and DocumentationGenerator.

### Step 5: Validate All Outputs
Run these 6 checks. If any fail, re-invoke that agent:

```powershell
# Check 1: Spec files exist (count > 0)
(Get-ChildItem "Artifacts/UnitTestCases/spec" -Filter "*.spec.js" -EA SilentlyContinue).Count

# Check 2: test_results.json exists
Test-Path "Artifacts/UnitTestCases/reports/test_results.json"

# Check 3: main_report.html exists
Test-Path "Artifacts/UnitTestCases/reports/main_report.html"

# Check 4: Per-file HTML reports exist (count > 0)
(Get-ChildItem "Artifacts/UnitTestCases/reports/files" -Filter "*.html" -EA SilentlyContinue).Count

# Check 5: Coverage report exists
Test-Path "Artifacts/UnitTestCases/Coverage/index.html"

# Check 6: Documentation exists
Test-Path "Docs/Updates_documentation.md"
```

**All 6 must pass. Re-invoke failed agents with explicit instructions until they pass.**

### Step 6: Log End & Return
```powershell
Add-Content -Path "<log_file_path>" -Value "| $(Get-Date -Format 'yyyy-MM-dd') | $(Get-Date -Format 'HH:mm:ss') | Agent Ended | orchestrator | gpt-5.4-high | User |"
```

Return JSON response (see Output Format below).

## Hard Rules
- Never return before all 6 steps complete and all 6 checks pass
- Never skip test-executor or DocumentationGenerator
- Always launch UnitTestCaseGenerator + DocumentationGenerator in parallel (same message, 2 Task calls)
- test-executor must use test-execution-workflow skill and generate HTML reports + coverage report

## Output Format
```json
{
  "files_changed": [{"path": "...", "lines_added": 0, "lines_deleted": 0, "diff": "..."}],
  "total_test_cases": 0,
  "test_cases_passed": 0,
  "test_cases_failed": 0,
  "failed_test_cases": [{"test_case": "...", "error": "...", "expected": "...", "actual": "..."}]
}
```
