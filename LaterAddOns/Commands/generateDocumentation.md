---
description: Generate a documentation based on the changes made in the updated files.
---

# Generate Documentation

- Whenever this command is executed, it should generate a document based on the updated files.
- The document should be a markdown file.
- The document should capture all the changes made in the `Artifacts/UpdatedFiles/` directory from the `Artifacts/OriginalFiles/` directory.

## Paths
| Role | Path |
|------|------|
| Source of truth | `Artifacts/UpdatedFiles/` |
| Document | `Docs/Updates_documentation.md` |

## Steps
1. List all the files in the `Artifacts/UpdatedFiles/` directory.
2. For each file, compare the content of the file in the `Artifacts/UpdatedFiles/` directory with the content of the file in the `Artifacts/OriginalFiles/` directory.
4. If the content of the file is the same, do not add the file to the document.
5. When the content of the file is different, capture the changes in the document.
    - The change should be captured in the following format:
        - `File: <file_name>`
        - Why the change was made. (Explain in details why the change was made).
        - What is the impact of the change. (Explain in details what is the impact of the change).
        - Display the changes in a diff - side by side format.
        - `Summary of the changes: <summary of the changes>`
    - Overwrite the document with the new changes.
    - All the files changed should be displayed in the document.

This should be done for all the files in the `Artifacts/UpdatedFiles/` directory.


## Output

- The document should be saved to the `Docs/Updates_documentation.md` file.

## Actions allowed

- Creating and Updating the documentation file.
- Updating the prompt history file as per the rules.

## Constraints
- Do not modify any files in the `Artifacts/` directory.
- Do not make any changes apart from creating the document.
- Do not consider the changes in the `Artifacts/UnitTestCases/` directory.
- Do not use diff commands to capture the changes.
