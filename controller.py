from dotenv import load_dotenv
import subprocess
from utility import *
from FileNames import *
load_dotenv()

def fetch_from_db(conn):
    result = conn.getCode()
    write_json(result, RESPONSE_JSON, ORIGINAL_FILES)
    return result

def fetchXML(json_data):
    original_xml = json_data.get('OriginalValue')
    write_file(original_xml, FRONTEND_XML, ORIGINAL_FILES)

def runCursorAgent(prompt):
    print("Generating Code...")
    prompt_updated = f'''
    User Prompt:
    {prompt}
    
    STRICT GUIDELINES:
    Along with this I need the test cases, followed by the documentation for the code that has been generated. 
    Do not forget to save the test cases and the documentation in the respective files as mentioned in the instructions. 
    Use the Agent to generate the test cases and the documentation as mentiond in the pipeline.
    '''
    # print(prompt_updated)
    result = subprocess.run(
        ['cmd', '/c', 'cursor-agent', '-f', '-p', f'/orchestrator {prompt_updated}'],
        capture_output = True,
        text = True,
        encoding = 'utf-8'
    )

    if result.returncode == 0:
        print("Output:\n", result.stdout)
        print("Code Generated Successfully")

    else:
        print("Error:\n", result.stderr)
        print("Error: Code Generation Failed")

    return result.stdout

def update_tables(conn, json_data, code):
    tables_info = eval(json_data.get('UpdateTableJSON'))
    num_queries = len(tables_info['TableName'])
    for i in range(num_queries):
        t_name = tables_info['TableName'][i]
        c_name = tables_info['ColumnName'][i]
        id_name = tables_info['ID'][i]
        id = json_data.get(id_name)
        conn.updateCode(table_name=t_name, column_name=c_name, code=code, id = id)
    print("Tables Updated Successfully")

def fetchCS(conn, json_data):
    function_id = json_data.get('FunctionID')
    xml_code = conn.extractXMLfromScriptTable(function_id)
    write_file(xml_code, BACKEND_XML, ORIGINAL_FILES)

    new_row_id = conn.createRecordInCustomTable(xml_code)
    
    return new_row_id, xml_code
    
def updateCS(conn, xml_code, function_id, new_row_id):
    try:
        cs_code = read_file(CSHARP_CODE, UPDATED_FILES)
        updated_xml_code = insert_csharp_into_xml(xml_code, cs_code)
        write_file(updated_xml_code, CS_UPDATED_XML, UPDATED_FILES)

        # Updating the XML file in the tables
        conn.updateXMLToScriptTable(updated_xml_code, function_id)
        conn.updateXMLToCustomTable(updated_xml_code, new_row_id)

        return cs_code
    except FileNotFoundError as e:
        print("Error: backendCode.cs file not found", e)
    except Exception as e:
        print(f"Error updating code: {e}")


conn = getDBConnection()
os.makedirs(ORIGINAL_FILES, exist_ok=True)
os.makedirs(UPDATED_FILES, exist_ok=True)
def execute(json_data):
    write_json(json_data, RESPONSE_JSON, ORIGINAL_FILES)
    id = json_data.get('ID')
    conn.updateDataReadFlag(id)

    function_type = json_data.get('FunctionType')
    prompt = json_data.get('Prompt')
    function_id = json_data.get('FunctionID')

    if function_type == 28:
        fetchXML(json_data)
        print("Generated XML")
    elif function_type == 9:
        new_row_id, xml_code = fetchCS(conn, json_data)
        print(f"Record created in Custom table, ID={new_row_id}")

    changes = runCursorAgent(prompt)
    print("Code Generated Completed")
    if function_type == 28:
        updated_code = read_file(FRONTEND_XML_UPDATED, UPDATED_FILES)
    elif function_type == 9:
        updated_code = updateCS(conn, xml_code, function_id, new_row_id)

    update_tables(conn, json_data, updated_code)

    try:
        test_result = read_json('test_results.json', r'Artifacts\UnitTestCases\reports')
        print(f"Test cases failed: {test_result.get('test_cases_failed')}")
    except FileNotFoundError:
        test_result = None
        print("Warning: test_results.json not found — UnitTestCaseGenerator may not have completed.")

    return {
        "changes": changes,
        "test_result": test_result,
        "status": 200
    }
