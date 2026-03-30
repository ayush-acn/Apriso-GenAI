# All Unique Prompts

## 73. Generate/update unit tests for FECode_updated.xml (InventoryClass UI + mapping)
**Date:** 3/27/2026 | **Model:** gpt-5.3-codex-fast

> Workspace root: D:\Codes\Phase2-WIP
> Target updated code file: D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\FECode_updated.xml
>
> Generate or update unit tests for this file in the workspace's existing unit test location.
> Requirements:
> - Do not modify files under Artifacts/UpdatedFiles.
> - Cover new InventoryClass UI behavior and createContainer/createContainerInput mapping where testable.
> - Reuse existing extraction/testing tooling if present.
>
> Return:
> 1) files created/updated
> 2) commands run (if any)
> 3) blockers/assumptions.

---

## 72. Generate/update unit tests for FECode_updated.xml (InventoryClass mapping)
**Date:** 3/27/2026 | **Model:** gpt-5.3-codex-fast

> Workspace root: D:\Codes\Phase2-WIP
>
> A code file was generated/updated:
> - D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\FECode_updated.xml
>
> Please generate or update unit tests for this file in the workspace's existing unit test location.
> Requirements:
> - Do not modify files under Artifacts/UpdatedFiles.
> - Cover the new InventoryClass UI behavior and createContainer/createContainerInput mapping where testable.
> - Reuse existing test/extraction tooling if present.
>
> Return:
> 1) files created/updated
> 2) commands run (if any)
> 3) blockers/assumptions.

---

## 71. FECode_updated.xml — concise documentation (four focus areas)
**Date:** 3/27/2026 | **Model:** Composer

> Workspace root: D:\Codes\Phase2-WIP
>
> A code file was generated/updated:
> - D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\FECode_updated.xml
>
> Please generate or update concise documentation for this change in the appropriate docs location in the workspace.
> Focus on:
> 1) New InventoryClass HTML input/datalist
> 2) Datalist population from InventoryClassDesc/InventoryClassID
> 3) Session storage key handling for invClass
> 4) createContainerInput/createContainer mapping to PInvClass
>
> Return:
> - Files created/updated
> - Brief summary of documentation contents.

---

## 70. Add InventoryClass form field and InvClass mapping
**Date:** 3/27/2026 | **Model:** gpt-5.3-codex-fast

> I want to add a new HTML form field InventoryClass . This datalist option's display text will be from array qInventoryClassDesc. Datalist option's value will be from array qInventoryClassID . Dropdown syntax should be similar to dropdown ID productInput. In createContainer and createContainerInput function, create a new input InvClass as the value selected from the status option's field.

---

## 69. Add InventoryClass HTML form field with datalist
**Date:** 3/27/2026 | **Model:** Claude Sonnet 4.5

> I want to add a new HTML form field "InventoryClass" . This datalist option's display text will be from array "qInventoryClassDesc". Datalist option's value will be from array "qInventoryClassID ". Dropdown syntax should be similar to dropdown ID productInput. In createContainer and createContainerInput function, create a new input InvClass as the value selected from the status option's field.

---

## 68. FECode_updated.xml — Inventory Class documentation
**Date:** 3/27/2026 | **Model:** Composer

> Generate documentation for the updated file at d:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\FECode_updated.xml
>
> The changes made include:
> 1. Added a new HTML form field "InventoryClass" with id "inventoryClassInput" and datalist "inventoryClassList"
> 2. The datalist is populated using arrays qInventoryClassDesc (for display text) and qInventoryClassID (for values)
> 3. Added session storage handling for the new field with key "invClass"
> 4. Updated createContainerInput() function to include invClass property
> 5. Updated createContainer() function to set $Context.outputs.PInvClass with the selected value
> 6. Updated resetContainer() function to clear the inventoryClassInput field
>
> Please generate comprehensive documentation for these changes.

---

## 67. Documentation for SimpleServer_updated.cpp
**Date:** 3/27/2026 | **Model:** Composer

> Workspace root: D:\Codes\Phase2-WIP
> A new code file was generated/updated:
> - D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
>
> Please generate or update documentation for this file in the appropriate docs location in the workspace.
> Requirements:
> - Explain purpose, behavior, and how to build/run on Windows.
> - Mention no external libraries and Winsock2 dependency.
> - Keep content concise and readable.
> Return: files created/updated and a short summary.

---

## 66. Generate/update unit tests for new SimpleServer_updated.cpp
**Date:** 3/27/2026 | **Model:** gpt-5.3-codex-fast

> Workspace root: D:\Codes\Phase2-WIP
> A new code file was generated:
> - D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
>
> Please generate or update unit tests for this file in the appropriate test location in the workspace.
> Requirements:
> - Do not modify files under Artifacts/UpdatedFiles.
> - Prefer practical tests for behavior that can be validated.
> - If socket integration tests are not feasible, add clearly scoped test stubs/documented limitations.
> Return:
> 1) files created/updated
> 2) commands run (if any)
> 3) blockers/assumptions.

---

## 65. Simple C++ server (Winsock, Artifacts)
**Date:** 3/27/2026 | **Model:** Auto (Cursor agent)

> create a simple server in C++ to get a request and return a response. Keep thte code simple and readable. Do not use any external libraries. caeate the file in the Artifacts/UpdatedFiles/ directory and name it SimpleServer_updated.cpp

---

## 64. UnitTestCaseGenerator (slash command)
**Date:** 3/27/2026 | **Model:** Auto (Cursor agent)

> /UnitTestCaseGenerator

---

## 63. Unit tests for UpdatedFiles (Jasmine, ScriptCode, XML, C++ note)
**Date:** 3/27/2026 | **Model:** Auto (Cursor agent)

> You are generating unit test cases for the Phase2-WIP project at D:\Codes\Phase2-WIP.
>
> **Target files under Artifacts/UpdatedFiles (read these and generate tests):**
> 1. `D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\binarySearch_updated.js` - exports binarySearch via module.exports
> 2. `D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp` - Windows Winsock HTTP server (may need minimal test strategy or skip integration-heavy parts)
> 3. `D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\ScriptCode.cs` - C# logic snippet (quality switch), not a full class
> 4. `D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\FECode_updated.xml` and `CSUpdatedCode.xml` if testable
>
> **Project constraints:**
> - package.json uses Jasmine: `"test": "node Artifacts/UnitTestCases/tools/run-jasmine.js"` but `Artifacts/UnitTestCases` may not exist yet — create the folder structure and files as needed.
> - CommonJS (type: commonjs), devDependencies: jasmine, jsdom, nyc.
> - Place Jasmine specs under `Artifacts/UnitTestCases/spec/` with naming like `binarySearch_updated.spec.js` matching the source file pattern used in OldFiles (e.g. FECode_updated.spec.js).
>
> **Deliverables:**
> 1. Create `Artifacts/UnitTestCases/tools/run-jasmine.js` that loads all `*.spec.js` from `Artifacts/UnitTestCases/spec/` and runs Jasmine programmatically.
> 2. Create comprehensive Jasmine tests for `binarySearch_updated.js` (found, not found, empty array, single element, boundaries).
> 3. For ScriptCode.cs logic: if pure JS mirror tests are appropriate, add a small test helper OR document that C# tests need xUnit/NUnit in a separate project — prefer adding `ScriptCode.spec.js` that reimplements the same rules in test expectations OR tests a small extracted mapping if you add a tiny JS module under UpdatedFiles (avoid modifying original UpdatedFiles if possible — actually user asked for tests for updated files; you may add test-only helpers under UnitTestCases).
> 4. For C++/server: optional minimal notes or skip with comment.
>
> **Return to parent:** List all files created with full paths and a one-line summary of what each test file covers.

---

## 62. DocumentationGenerator (slash command)
**Date:** 3/27/2026 | **Model:** Auto (Cursor agent)

> /DocumentationGenerator

---

## 61. Create simple C++ server — output path specified
**Date:** 3/27/2026 | **Model:** Auto (Cursor agent)

> create a simple server in C++ to get a request and return a response. Keep thte code simple and readable. Do not use any external libraries. caeate the file in the Artifacts/UpdatedFiles/ directory and name it SimpleServer_updated.cpp

---

## 60. Create simple C++ server (no external libraries)
**Date:** 3/27/2026 | **Model:** gpt-5.3-codex-fast

> create a simple server in C++ to get a request and return a response. Keep thte code simple and readable. Do not use any external libraries.

---

## 59. Generate/update unit tests for SimpleServer_updated.cpp
**Date:** 3/27/2026 | **Model:** gpt-5.3-codex-fast

> Workspace root: D:\Codes\Phase2-WIP
> A code file was generated/updated: D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
> Please generate or update unit tests for this file in the appropriate test location in the workspace.
> Requirements:
> - Do not modify files under Artifacts/UpdatedFiles.
> - Prefer practical tests (e.g., response format construction or behavior that can be validated).
> - If direct socket integration tests are not feasible in this workspace, add clearly scoped test stubs/documented limitations.
> - Return: files created/updated, commands run (if any), and blockers/assumptions.

---

## 58. Generate or update documentation for SimpleServer_updated.cpp
**Date:** 3/27/2026 | **Model:** Composer

> Workspace root: D:\Codes\Phase2-WIP
> A code file was generated/updated: D:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
> Please generate or update documentation for this file in the appropriate docs location in the workspace.
> Requirements:
> - Explain purpose, behavior, and how to build/run on Windows.
> - Mention no external libraries and Winsock2 dependency.
> - Keep content concise and readable.
> - Return: files created/updated and a short summary.

---

## 57. Update documentation for simplified SimpleServer (Windows / Winsock2)
**Date:** 3/27/2026 | **Model:** GPT-5.4

> Update documentation for the simplified C++ server code at:
> - d:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
>
> The code has been simplified to remove cross-platform complexity and error checking. It now targets Windows only with Winsock2 and is much shorter and more readable.
>
> Requirements:
> - Update the existing documentation to reflect the simpler implementation.
> - Mention it's Windows-specific now and requires Winsock2.
> - Return which files you updated.

---

## 56. Simplify C++ server code
**Date:** 3/27/2026 | **Model:** GPT-5.4

> Can you write a simpler code for setting up ther server

---

## 55. Generate tests for binarySearch and SimpleServer
**Date:** 3/27/2026 | **Model:** GPT-5.4

> Generate or update unit tests for the newly generated code files in this workspace. Focus on these files:
> - d:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\binarySearch_updated.js
> - d:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
>
> Requirements:
> - Add tests in the appropriate test location without modifying the UpdatedFiles artifacts themselves.
> - Prioritize practical coverage and edge cases.
> - If running tests is supported, run them and report results.
> - Return which files you created or updated, commands run, and any blockers.

---

## 54. Document binarySearch and SimpleServer updated artifacts
**Date:** 3/27/2026 | **Model:** GPT-5.2

> Generate or update documentation for the newly generated code files in this workspace. Focus on these files:
> - d:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\binarySearch_updated.js
> - d:\Codes\Phase2-WIP\Artifacts\UpdatedFiles\SimpleServer_updated.cpp
>
> Requirements:
> - Document purpose, inputs/outputs, and usage.
> - Update or create documentation in the appropriate workspace location.
> - Return which files you created or updated and any assumptions.

---

## 53. Generate JS binary search and C++ server
**Date:** 3/27/2026 | **Model:** GPT-5.4

> Write a JS Code to do the binarysearch and a C++ code making a simple server to get a request in updatedFiles Dir

---

## 52. Simplify agent invocation rule
**Date:** 3/27/2026 | **Model:** GPT-5.4

> Edit the @.cursor/rules/agent-invocation.mdc rule. Write a simple rule that when the parent agent called either by CLI or Editor or via any other mode. When it completes the code generation it should respawn 2 subagents for the task of documentation and Unit Test case generation in parallel.
>
> Donot complicate the rule keep it ssimple

---

## 51. Run UnitTestCaseGenerator
**Date:** 3/27/2026 | **Model:** GPT-5.4

> /UnitTestCaseGenerator

---

## 50. Generate workspace unit tests
**Date:** 3/27/2026 | **Model:** GPT-5.4

> You are generating unit tests for this workspace.
>
> Workspace root: d:\Codes\Phase2-WIP
> Relevant updated files under Artifacts/UpdatedFiles:
> - Artifacts/UpdatedFiles/FECode_updated.xml
> - Artifacts/UpdatedFiles/CSUpdatedCode.xml
> - Artifacts/UpdatedFiles/ScriptCode.cs
>
> Requirements:
> - Generate test cases for every relevant file under Artifacts/UpdatedFiles.
> - Target 100% code and condition coverage, with strong edge-case coverage.
> - Do not modify any files under Artifacts/UpdatedFiles.
> - Keep specs/helpers under Artifacts/UnitTestCases.
> - Coverage report should use coverage/ and be included in the HTML report.
> - Keep plain-language test descriptions in the HTML report (`plain:` story style).
> - If there are XML files, use the existing extract workflow/tooling as appropriate.
> - After generating/updating tests, run the appropriate commands to produce reports if the project/tooling supports it.
> - If tests fail, preserve/report failure details and explain why.
>
> Please perform the work autonomously and return:
> 1. Which files you created or updated.
> 2. Which commands you ran and whether they passed.
> 3. Any failures, blockers, or assumptions.
> 4. Where the final report can be found.

---

## 49. Generate test cases (UpdatedFiles playbook)
**Date:** 3/26/2026 | **Model:** Auto

> /generateTestCases

---

## 48. Ping — check code working
**Date:** 3/26/2026 | **Model:** Auto

> Ping me to check if the code is working

---

## 47. Generate updated-files documentation
**Date:** 3/26/2026 | **Model:** GPT-5.4

> /generateDocumentation

---

---

## 46. Generate unit tests — full UpdatedFiles (fast path)
**Date:** 3/26/2026 | **Model:** Grok 4.20

> ---
> description: Generate full unit tests for Artifacts/UpdatedFiles and refresh HTML reports (fast path, plain-language detail)
> ---
>
> # Generate unit tests - `UpdatedFiles` (fast)
>
> - Run this playbook against **every** relevant file under `Artifacts/UpdatedFiles/` (e.g. `.xml`, `.js`, `.cs`). Test the **whole** artifact behavior.
> - There should be **100%** Code and condition coverage.
> - Put more focus on the **edge cases**.
>
> **Stack (unchanged):** 
> - Jasmine + jsdom for JS; 
> - `tools/extract-xml-screen.js` for Apriso XML → `extracted/.../screen.js`;
> - `spec/helpers/load-extracted-screen.js` + `setup.js`; `tools/build-html-report.js` for HTML. 
> - use xUnit/NUnit for `.cs` under `UnitTestCases/cs/`.
>
> ## Paths
>
> | Role | Path |
> |------|------|
> | Source of truth | `Artifacts/UpdatedFiles/` |
> | Tests & tooling | `Artifacts/UnitTestCases/` |
> | Extracted JS/CSS (from XML) | `Artifacts/UnitTestCases/extracted/<basename>/` |
> | Jasmine specs | `Artifacts/UnitTestCases/spec/**/*.spec.js` |
> | Master HTML report | `Artifacts/UnitTestCases/reports/index.html` |
> | Per-spec-file HTML | `Artifacts/UnitTestCases/reports/files/*.html` |
>
> Coverage (`coverage/`) report should be generated and included in the HTML report.
>
> ## Plain language in HTML (keep this)
>
> - Reports stay **interactive**: management summary + table; **click a test** → modal shows the **`plain:`** story in normal language (not source code). 
> - Technical name stays in the collapsible “for developers” block; failures stay under technical details.
>
> ```javascript
> it("createContainer passes Quality ...", async function () { ... });
> ```
>
> (full prompt continues...)

---

## 45. Sleep 3s then ping — code working
**Date:** 3/26/2026

> sleep for 3 seconds and then ping me to check if the code is working

---

## 44. Sleep then ping — code working check
**Date:** 3/26/2026

> sleep for 5 seconds and then ping me to check if the code is working

---

*(Previous entries preserved...)*

