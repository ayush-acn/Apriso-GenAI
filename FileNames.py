import os

CWD = os.path.dirname(os.path.abspath(__file__))

FILES_DIR = os.path.join(CWD, 'Artifacts')

# Original Files
ORIGINAL_FILES = os.path.join(FILES_DIR, 'OriginalFiles')
RESPONSE_JSON = 'response.json'
FRONTEND_XML = 'FECode.xml'
BACKEND_XML = 'BECode.xml'

# Updated Files
CSHARP_CODE = 'ScriptCode.cs'
UPDATED_FILES = os.path.join(FILES_DIR, 'UpdatedFiles')
FRONTEND_XML_UPDATED = 'FECode_updated.xml'
CS_UPDATED_XML = 'CSUpdatedCode.xml'


# MODEL_NAME = 'claude-4.5-sonnet'
MODEL_NAME = 'gemini-3.1-pro'