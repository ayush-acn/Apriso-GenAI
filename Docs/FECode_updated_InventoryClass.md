# FECode_updated.xml — InventoryClass

Concise reference for the InventoryClass UI and save flow in `Artifacts/UpdatedFiles/FECode_updated.xml` (embedded `HtmlScreen` HTML/JS).

## 1. InventoryClass HTML: input + datalist

- **Label:** `InventoryClass:`
- **Input:** `id="invClassInput"`, `type="text"`, `list="invClassList"`
- **Datalist:** `id="invClassList"` (empty in markup; options are filled at runtime)

Same pattern as Product, UOM, and Status: text field with browser autocomplete from a bound datalist.

## 2. Datalist population (`InventoryClassDesc` / `InventoryClassID`)

On `$(function () { ... })` load:

- Reads parallel arrays from context: `$Context.inputs.InventoryClassID` and `$Context.inputs.InventoryClassDesc` (default `[]` if missing).
- Loops while **both** indices are in range (`j < length` of each array).
- For each index `j`: appends to `#invClassList` an `<option>` with:
  - **`value`** = `InventoryClassID[j]` (the ID sent on save)
  - **`label`** and visible text = `InventoryClassDesc[j]` (user-facing description)

Mirrors the Status list pattern (`QualityDesc` + `InventoryStatus`), but uses ID as the option value so the stored/submitted value is the class identifier.

## 3. Session storage: `invClass`

- **Key:** `invClass`
- **When:** `input` and `change` on elements matching `[id$="invClassInput"]`
- **Value:** `$(this).val()` (current input text; typically the selected option’s **value**, i.e. ID, when chosen from the list)

**Reset:** `resetContainer()` clears all `sessionStorage`, clears `#invClassInput`, and clears other fields.

## 4. `createContainerInput` → `createContainer` → `PInvClass`

| Step | Behavior |
|------|----------|
| `createContainerInput()` | Returns an object including `invClass: sessionStorage.getItem("invClass") \|\| ""` along with `product`, `quantity`, `uom`, `description`, `status`. |
| `createContainer()` | Sets `$Context.outputs.Action = 'SAVE'`, maps other fields from `createInput`, then **`$Context.outputs.PInvClass = createInput.invClass`**, clears `sessionStorage`, calls `$Context.submit()`. |

So **`PInvClass`** is the scalar output carrying the Inventory Class value (aligned with datalist **values** from `InventoryClassID` when the user picks from the list).

**Screen wiring:** `HtmlScreenOutputs` includes `PInvClass` (Char, Scalar). Screen inputs `InventoryClassID` and `InventoryClassDesc` supply the datalist data.
