from dotenv import load_dotenv
import subprocess
from utility import *
from FileNames import *
load_dotenv()


def fetch_from_db(conn):
    result = conn.getCode()
    write_json(result, RESPONSE_JSON, ORIGINAL_FILES)
    id = result.get('ID')
    conn.updateDataReadFlag(id)
    return result

def fetchXML(json_data):
    # Can Add filename and path to the function
    original_xml = json_data.get('OriginalValue')
    write_file(original_xml, FRONTEND_XML, ORIGINAL_FILES)

def runCursorAgent(prompt):
    print("Generating Code...")
    model = 'gpt-5.3-codex-fast'
    result = subprocess.run(
        ['cmd', '/c', 'cursor-agent', '-f', '-p', prompt,'--model', model],
        capture_output = True,
        text = True
    )

    if result.returncode == 0:
        print("Output:\n", result.stdout)
        print("Code Generated Successfully")
    else:
        print("Error:\n", result.stderr)
        print("Error: Code Generation Failed")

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


if __name__ == '__main__':
    conn = getDBConnection()
    os.makedirs(ORIGINAL_FILES, exist_ok=True)
    os.makedirs(UPDATED_FILES, exist_ok=True)
    
    while True:
        inp = int(input("--------------------------------------------------------------\n0 - Exit\n1 - Fetch\n2 - Update\n"))
        if inp == 0:
            exit(0)
        elif inp == 1:
            json_data = fetch_from_db(conn)
            function_type = json_data.get('FunctionType')
            prompt = json_data.get('Prompt')
            if function_type == 28:
                fetchXML(json_data)
                print("Generated XML")
            elif function_type == 9:
                new_row_id, xml_code = fetchCS(conn, json_data)
                print(f"Record created in Custom table, ID={new_row_id}")
            
            runCursorAgent(prompt)
            # Human in the loop
        elif inp == 2:
            function_id = json_data.get('FunctionID')
            if function_type == 28:
                updated_code = read_file(FRONTEND_XML_UPDATED, UPDATED_FILES)
            elif function_type == 9:
                updated_code = updateCS(conn, xml_code, function_id, new_row_id)

            update_tables(conn, json_data, updated_code)