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


MODEL_NAME = 'gpt-5.3-codex-fast'
# MODEL_NAME = 'claude-4.6-sonnet-medium'
# MODEL_NAME = 'gpt-5.4-high-fast'