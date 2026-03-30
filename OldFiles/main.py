from dotenv import load_dotenv
import os
import json
from DBConnection import QueryExecutor
import subprocess
import re
from xml.sax.saxutils import escape
 
 
load_dotenv()
 
def fetch(conn):
    result = conn.getCode()
    Prompt = result.get('Prompt')

    with open('res.json', 'w', encoding='utf-8') as f:
        json.dump(eval(str(result)), f, indent=2, default=str)
 
    original_value = result.get('OriginalValue')
    with open('phase2_OGCode.xml', 'w', encoding='utf-8') as f:
        f.write(original_value if original_value is not None else '')
    print("Fetched the code from the DB")
    return Prompt

def updateXML(conn):
    try:
        with open('phase2_updated.xml', 'r', encoding='utf-8') as file:
            code = file.read()
        with open('res.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
 
        db_info = eval(data.get('UpdateTableJSON'))
        num_queries = len(db_info['TableName'])
 
        for i in range(num_queries):
            t_name = db_info['TableName'][i]
            c_name = db_info['ColumnName'][i]
            id_name = db_info['ID'][i]
            id = data.get(id_name)
            print(f"Updating {t_name} table, column {c_name} with value {code} for ID {id}")
            conn.updateCode(table_name=t_name, column_name=c_name, code=code, id = id)

    except FileNotFoundError as e:
        print("Error: phase2_updated.xml file not found", e)
    except Exception as e:
        print(f"Error updating code: {e}")
 
def updateCS(conn):
    try:
        result = conn.getCode()
        Prompt = result.get('Prompt')
        with open('res.json', 'w', encoding='utf-8') as f:
            json.dump(eval(str(result)), f, indent=2, default=str)

        with open('res.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
    

        # Extract XML from script table
        function_id = data.get('FunctionID')
        xml_code = conn.extractXMLfromScriptTable(function_id)

        with open('phase2_BackendCode.xml', 'w', encoding='utf-8') as f:
            f.write(xml_code)
        # Creating record in Custom table
        new_row_id = conn.createRecordInCustomTable(xml_code)
        if new_row_id is not None:
            print(f"Record created in Custom table, ID={new_row_id}")
        else:
            print("Record creation in Custom table failed or returned no ID")

        prompt = data.get('Prompt')
        print("Generating C# code...")
        result = subprocess.run(
            ['cmd', '/c', 'cursor-agent', '-p', prompt,'--model', model],
            capture_output = True,
            text = True
        )

        # Updating the files
        with open('phase2_BackendScript.cs', 'r', encoding='utf-8') as file:
            cs_code = file.read()
        cs_code = cs_code.strip()
        print(cs_code)
        updated_xml_code = insert_csharp_into_xml(xml_code, cs_code)

        with open('phase2_BackendCode_updated.xml', 'w', encoding='utf-8') as f:
            f.write(updated_xml_code)
        print('Code UPdated')

        # Updating the XML file in the script table
        conn.updateXMLToScriptTable(updated_xml_code, function_id)
    
        # Updating the C# code in the FUNCTION_ table
        conn.updateXMLToCustomTable(updated_xml_code, new_row_id)


        # UPDate similar to XML update
        db_info = eval(data.get('UpdateTableJSON'))
        num_queries = len(db_info['TableName'])
        for i in range(num_queries):
            t_name = db_info['TableName'][i]
            c_name = db_info['ColumnName'][i]
            id_name = db_info['ID'][i]
            id = data.get(id_name)
            print(f"Updating {t_name} table, column {c_name} with value {cs_code} for ID {id}")
            conn.updateCode(table_name=t_name, column_name=c_name, code=cs_code, id = id)
        


    except FileNotFoundError as e:
        print("Error: backendCode.cs file not found", e)
    except Exception as e:
        print(f"Error updating code: {e}")

def insert_csharp_into_xml(xml_str, cs_content):
    escaped_cs_content = escape(cs_content)

    # Replace both <Source /> and <Source>...</Source> forms.
    replacement = f"<Source>\n{escaped_cs_content}\n</Source>"

    # Case 1: self-closing tag.
    new_xml, count = re.subn(
        r"<source\s*/>",
        replacement,
        xml_str,
        flags=re.IGNORECASE
    )
    if count > 0:
        return new_xml

    # Case 2: open/close tag with optional existing content.
    new_xml, count = re.subn(
        r"<source\b[^>]*>.*?</source>",
        replacement,
        xml_str,
        flags=re.DOTALL | re.IGNORECASE
    )
    if count > 0:
        return new_xml

    # Case 3: Source tag not present - inject before </Script>.
    return re.sub(
        r"</script>",
        f"{replacement}</Script>",
        xml_str,
        flags=re.IGNORECASE
    )

def getDBConnection():
    DB_STRING = os.getenv('DB_CONNECTION_STRING')
    DB_SERVER = os.getenv('DB_SERVER')
    DB_NAME = os.getenv('DB_NAME')
    DB_STRING = DB_STRING.format(server=DB_SERVER, database=DB_NAME)
    return QueryExecutor(DB_STRING)
 
model = 'gpt-5.3-codex-fast'
if __name__ == '__main__':
    conn = getDBConnection()

    while True:
        inp= int(input("--------------------------------------------------------------\n0 - Exit\n1 - Load from DB\n2 - Update to DB\n"))
        if inp == 0:
            exit(0)
        elif inp == 1:
            prompt = fetch(conn)
            with open('res.json', 'r') as f:
                res = json.load(f)
            prompt = res.get('Prompt')
            print("Generating Code...")
            result = subprocess.run(
                ['cmd', '/c', 'cursor-agent', '-f', '-p', prompt,'--model', model],
                capture_output = True,
                text = True
            )
 
            print("Output:")
            print(result.stdout)
            print("Error:")
            print(result.stderr)
 
            print("Code Updated")
        elif inp == 2:
            with open('res.json', 'r') as f:
                res = json.load(f)
            FunctionType = res.get('FunctionType')

            if FunctionType == 28:
                updateXML(conn)
                print('using XML')
            elif FunctionType == 9:
                updateCS(conn)
                print('using C#')
