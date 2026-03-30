---
description: Generate full unit tests for Artifacts/UpdatedFiles and refresh HTML reports (fast path, plain-language detail)
---

# Generate unit tests - `UpdatedFiles` (fast)

- Run this playbook against **every** relevant file under `Artifacts/UpdatedFiles/` (e.g. `.xml`, `.js`, `.cs`). Test the **whole** artifact behavior.
- There should be **100%** Code and condition coverage.
- Put more focus on the **edge cases**.
- Also generate the covereage report for the tests. This should be done for all the files in the `Artifacts/UpdatedFiles/` directory and should be included in the HTML report. The coverage report should be generated using the `coverage/` directory.

**Stack (unchanged):** 
- Jasmine + jsdom for JS; 
- `tools/extract-xml-screen.js` for Apriso XML → `extracted/.../screen.js`;
- `spec/helpers/load-extracted-screen.js` + `setup.js`; `tools/build-html-report.js` for HTML. 
- use xUnit/NUnit for `.cs` under `UnitTestCases/cs/`.

## Paths

| Role | Path |
|------|------|
| Source of truth | `Artifacts/UpdatedFiles/` |
| Tests & tooling | `Artifacts/UnitTestCases/` |
| Extracted JS/CSS (from XML) | `Artifacts/UnitTestCases/extracted/<basename>/` |
| Jasmine specs | `Artifacts/UnitTestCases/spec/**/*.spec.js` |
| Master HTML report | `Artifacts/UnitTestCases/reports/index.html` |
| Per-spec-file HTML | `Artifacts/UnitTestCases/reports/files/*.html` |

Coverage (`coverage/`) report should be generated and included in the HTML report.

## Plain language in HTML (keep this)

- Reports stay **interactive**: management summary + table; **click a test** → modal shows the **`plain:`** story in normal language (not source code). 
- Technical name stays in the collapsible “for developers” block; failures stay under technical details.

```javascript
it("createContainer passes Quality ...", async function () { ... });
```

## Fast run (recommended)

From `Artifacts/UnitTestCases/`:

1. **`npm run extract`** — only if `UpdatedFiles` contains `.xml` (Apriso screens). If there is no `.xml`, skip this step.
2. **`npx jasmine --config=jasmine.json`** — run specs **without** `nyc` for speed.
3. **`node tools/build-html-report.js`** — refresh `reports/index.html` and `reports/files/*.html`.

Do **not** run `npm run diffs` for this workflow.

## When you need coverage

Run your existing **`npm run test`** (or whatever wraps `nyc` + jasmine), then **`node tools/build-html-report.js`**.

## What to generate / update

1. List files in `Artifacts/UpdatedFiles/` you care about.
2. For **`.xml`**: rely on extract + specs against `extracted/<basename>/screen.js`.
3. For **`.js`**: specs under `spec/js/` or next to existing layout.
4. For **`.cs`**: tests under `UnitTestCases/cs/` as appropriate.
5. Cover **full** behavior of each file (main paths, validations, key operations), still using **`plain:`** on every `it`.

## Constraints

- Do not modify files under `Artifacts/UpdatedFiles/` except when the user explicitly asks.
- Keep specs and helpers under `Artifacts/UnitTestCases/`.
- Point the user to `reports/index.html` after a successful run.

## If tests fail

Keep this in the report and Explain in details why the test failed and what can be edited. 
