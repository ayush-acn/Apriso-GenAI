# Updated Files Documentation

## File: FECode_updated.xml

### Why the change was made
The `Status` field was added to the Apriso form so users can explicitly provide inventory status at entry time, instead of relying on implicit/default status behavior. This change aligns UI input with backend output expectations by wiring status options from `$Context.inputs.QualityDesc` (display labels) and `$Context.inputs.InventoryStatus` (submitted values).  
The update also ensures status survives user interactions through `sessionStorage` and is submitted as part of the save transaction.

### Impact of the change
The form now captures and submits inventory status as `PInventoryStatus`, which improves data completeness for downstream processing.  
Status options are now dynamically populated from context inputs, so the UI reflects current backend-provided status sets without hardcoding.  
Reset behavior is improved by clearing `statusInput` and session storage state, reducing stale-value submissions.  
`createContainerInput()` remains the session-backed source for `InvStatus`, while `createContainer()` now consumes that value and maps it into `$Context.outputs.PInventoryStatus`.

### Changes (side-by-side)

| Area | Original (`Artifacts/OriginalFiles/FECode.xml`) | Updated (`Artifacts/UpdatedFiles/FECode_updated.xml`) |
|---|---|---|
| Status form field HTML | ```html<br/><!-- no status field in form -->``` | ```html<br/>&lt;label&gt;Status:&lt;/label&gt;<br/>&lt;input type="text" id="statusInput" list="statusList" onchange="onStatusChange(this)"&gt;<br/>&lt;datalist id="statusList"&gt;&lt;/datalist&gt;``` |
| Status datalist population | ```javascript<br/>var qDataDesc = $Context.inputs.QualityDesc || [];<br/>var qDataValue = $Context.inputs.InventoryStatus || [];<br/><!-- no option append loop -->``` | ```javascript<br/>var qDataDesc = $Context.inputs.QualityDesc || [];<br/>var qDataValue = $Context.inputs.InventoryStatus || [];<br/>qDataDesc.forEach(function (desc, i) {<br/>  var val = qDataValue[i] || desc;<br/>  $("#statusList").append("&lt;option value='" + val + "'&gt;" + desc + "&lt;/option&gt;");<br/>});``` |
| Session storage handling | ```javascript<br/>$(document).on("input change", '[id$="statusInput"]', function () {<br/>  sessionStorage.setItem("InvStatus", $(this).val());<br/>});<br/>function onStatusChange(input) {<br/>  sessionStorage.setItem("InvStatus", $(input).val());<br/>}<br/>function resetContainer() {<br/>  sessionStorage.clear();<br/>  $('[id$="productInput"]').val("");<br/>  $('[id$="quantity"]').val("");<br/>  $('[id$="uomInput"]').val("");<br/>  $('[id$="proddesc"]').text("");<br/>}``` | ```javascript<br/>$(document).on("input change", '[id$="statusInput"]', function () {<br/>  sessionStorage.setItem("InvStatus", $(this).val());<br/>});<br/>function onStatusChange(input) {<br/>  sessionStorage.setItem("InvStatus", $(input).val());<br/>}<br/>function resetContainer() {<br/>  sessionStorage.clear();<br/>  $('[id$="productInput"]').val("");<br/>  $('[id$="quantity"]').val("");<br/>  $('[id$="uomInput"]').val("");<br/>  $('[id$="statusInput"]').val("");<br/>  $('[id$="proddesc"]').text("");<br/>}``` |
| Container mapping (`createContainerInput` / `createContainer`) | ```javascript<br/>function createContainerInput() {<br/>  return { InvStatus: sessionStorage.getItem("InvStatus") || "" };<br/>}<br/>function createContainer() {<br/>  var createInput = createContainerInput();<br/>  var InvStatus = createInput.InvStatus || "";<br/>  $Context.outputs.PProductNo = product;<br/>  $Context.outputs.PProdDesc = description;<br/>  $Context.outputs.PQuantity = quantity;<br/>  $Context.outputs.PUOM = uom;<br/>  sessionStorage.clear();<br/>  $Context.submit();<br/>}``` | ```javascript<br/>function createContainerInput() {<br/>  return { InvStatus: sessionStorage.getItem("InvStatus") || "" };<br/>}<br/>function createContainer() {<br/>  var createInput = createContainerInput();<br/>  var InvStatus = createInput.InvStatus || "";<br/>  $Context.outputs.PProductNo = product;<br/>  $Context.outputs.PProdDesc = description;<br/>  $Context.outputs.PQuantity = quantity;<br/>  $Context.outputs.PUOM = uom;<br/>  $Context.outputs.PInventoryStatus = InvStatus;<br/>  sessionStorage.clear();<br/>  $Context.submit();<br/>}``` |

### Summary of the changes
`FECode_updated.xml` introduces a fully wired `Status` input flow in the UI: form field + datalist option generation, status value persistence via `sessionStorage` (`InvStatus`), and output mapping in `createContainer()` to `$Context.outputs.PInventoryStatus`, with reset logic updated to clear the status control.
