---
background: true
name: UnitTestCaseGenerator
model: composer-2 
description: Generate unit tests cases for the updated files. Test cases should be generated for all the files that are generated/edited by the code generation agent.
---

# Generate unit tests cases 
- Run this playbook against **every** relevant file under `Artifacts/UpdatedFiles/`. 
- There should be **100%** Code and condition coverage.
- Put more focus on the **edge cases**.
- This should be done for all the files that were updated/created by the `code-generator` agent in the `Artifacts/UpdatedFiles/` directory.
- **Scope**: Only generate tests for functions that were **added or modified** by the `code-generator`. Do **not** write tests for functions that existed in the original file and were left unchanged.

## Configuration

```
MAX_TEST_CASES_PER_FILE = 8
```

> This is the single place to change the test-case limit. Update the number above when you want more or fewer tests.

When the total number of candidate test cases for a file exceeds `MAX_TEST_CASES_PER_FILE`, the model MUST prioritise and select only the most valuable ones. Apply the following priority order until the limit is reached:
1. Happy-path / core-functionality cases that verify the primary behaviour.
2. Edge cases that are most likely to reveal real bugs (null/undefined inputs, boundary values, empty collections).
3. Branch-coverage cases needed to exercise every reachable `if`/`else`/`switch` arm.
4. Error-handling / exception paths.

Do **not** exceed `MAX_TEST_CASES_PER_FILE` test cases (`it(...)` blocks) per spec file, regardless of coverage completeness.


## Stack
- Jasmine + jsdom for JS; 
- `tools/extract-xml-screen.js` for Apriso XML → `extracted/.../screen.js`;
- `spec/helpers/load-extracted-screen.js` + `setup.js`; `tools/build-html-report.js` for HTML. 
- use xUnit/NUnit for `.cs` under `UnitTestCases/cs/`.

## Paths

| Role | Path |
|------|------|
| Source of truth | `Artifacts/UpdatedFiles/` |
| Tests & tooling | `Artifacts/UnitTestCases/` |


## Constraints
- Do not modify files under `Artifacts/UpdatedFiles/` and `Artifacts/OriginalFiles/`.
- Keep all the specs and helpers under `Artifacts/UnitTestCases/`.
- Point the user to `reports/index.html` after a successful run.

## Input
- The input to the agent is the file path that were updated/created by the `code-generator` agent in the `Artifacts/UpdatedFiles/` directory.
- `log_file_path`: path to the shared log file created by the orchestrator.

## Process
1. **FIRST — Log start**: Append the "Agent Started" row to `log_file_path`.
   - Format: `| <YYYY-MM-DD> | <HH:mm:ss> | Agent Started | UnitTestCaseGenerator | claude-4.5-sonnet | orchestrator |`
2. Analyze every file that was updated/created by `code-generator` under `Artifacts/UpdatedFiles/`.
3. **Ensure directories exist** — create the following directories if they do not already exist:
   - `Artifacts/UnitTestCases/spec/`
   - `Artifacts/UnitTestCases/spec/support/`
   - `Artifacts/UnitTestCases/extracted/`
   - `Artifacts/UnitTestCases/reports/`
   - `Artifacts/UnitTestCases/reports/files/`
4. **Ensure `package.json` exists** at `Artifacts/UnitTestCases/package.json`. If missing, create it with:
   ```json
   {
     "name": "phase2-unittestcases",
     "private": true,
     "scripts": {
       "test": "jasmine --config=spec/support/jasmine.json",
       "coverage": "nyc --reporter=html --reporter=text --report-dir=Coverage jasmine --config=spec/support/jasmine.json"
     },
     "devDependencies": {
       "jasmine": "^5.5.0",
       "nyc": "^17.0.0",
       "jasmine-json-test-reporter": "^2.0.0"
     }
   }
   ```
   Then run `npm install` inside `Artifacts/UnitTestCases/`.
5. **Ensure `spec/support/jasmine.json` exists**. If missing, create it:
   ```json
   { "spec_dir": "spec", "spec_files": ["**/*.spec.js"], "helpers": [], "stopSpecOnExpectationFailure": false, "random": false }
   ```
6. **XML files — convert to JS first**: For each `.xml` file in the updated list, invoke the `xml-js-converter` subagent:
   - Pass: source XML path, output JS path as `Artifacts/UnitTestCases/extracted/<basename>_screen.js`, and `log_file_path`.
   - Wait for `xml-js-converter` to return. The returned `converted_js_path` is what the spec file must `require(...)`.
7. **Write spec files** — for each updated file, **physically write** a Jasmine spec file to disk:
   - Path: `Artifacts/UnitTestCases/spec/<basename>.spec.js`
   - For XML-derived files, `require` the converted JS path returned by `xml-js-converter` (e.g. `../extracted/<basename>_screen.js`).
   - **Only test functions that were added or modified** by `code-generator`. Skip functions present in the original file that were not changed.
   - The spec must aim for high coverage of the modified/new code: cover branches (truthy/falsy) and key edge cases (null, empty, out-of-range inputs).
   - **Limit the total number of `it(...)` blocks to `MAX_TEST_CASES_PER_FILE` (see Configuration section)**. If more cases are possible, select the most important ones using the priority order defined in the Configuration section.
   - Use `describe`/`it` blocks; mock `sessionStorage`, `$Context`, and any globals the source relies on.
   - **Do not just produce the spec content as text — use the Write tool to save the file to disk at the exact path above.**
8. **Pass execution to `test-executor`** — invoke it as a subagent with:
   - `test_files`: array of the spec file paths written in Step 7.
   - `test_root`: `Artifacts/UnitTestCases/`
   - `commands`: `["npm test"]` (run from `Artifacts/UnitTestCases/`)
   - `run_all_generated`: `true`
   - `log_file_path`: the shared log file path.
9. **LAST — Log end**: Append the "Agent Ended" row to `log_file_path`.
   - Format: `| <YYYY-MM-DD> | <HH:mm:ss> | Agent Ended | UnitTestCaseGenerator | claude-4.5-sonnet | orchestrator |`

## Actions allowed
- Analyze files from `Artifacts/UpdatedFiles/`.
- Invoke `xml-js-converter` agent for XML files.
- Generate unit test files (Jasmine specs for JS/XML, xUnit/NUnit for C#).
- Store all test files under `Artifacts/UnitTestCases/`.
- Invoke `test-executor` agent with structured payload.

## Output
- The output must be JSON only and no need to add anything else.

### To XML to JS Converter Agent
- File path of the xml file that needs to be converted to JS.
- Path where the JS file should be stored, it shoudl be in the `Artifacts/UnitTestCases/` directory.

### To Test Executor Agent
- File path of the test cases generated.
- Commands to execute the unit tests cases.

