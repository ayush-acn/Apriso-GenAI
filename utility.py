import os
import json
from DBConnection import QueryExecutor
import re
from xml.sax.saxutils import escape

def write_json(data, filename, path = './'):
    file_dir = os.path.join(path, filename)
    with open(file_dir, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, default=str)
    return True

def read_json(filename, path = './'):
    file_dir = os.path.join(path, filename)
    with open(file_dir, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def write_file(data, filename, path = './'):
    file_dir = os.path.join(path, filename)
    with open(file_dir, 'w', encoding='utf-8') as f:
        f.write(data)

def read_file(filename, path = './'):
    file_dir = os.path.join(path, filename)
    with open(file_dir, 'r', encoding='utf-8') as f:
        data = f.read()
    return data.strip()

def getDBConnection():
    DB_STRING = os.getenv('DB_CONNECTION_STRING')
    DB_SERVER = os.getenv('DB_SERVER')
    DB_NAME = os.getenv('DB_NAME')
    DB_STRING = DB_STRING.format(server=DB_SERVER, database=DB_NAME)
    return QueryExecutor(DB_STRING)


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
