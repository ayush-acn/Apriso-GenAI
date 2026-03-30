from sqlalchemy import create_engine, text
 
class DBConnection:
    def __init__(self, connection_string):
        self.engine = create_engine(connection_string)
    
    def executeSelectQuery(self, query, params=None):
        try:
            with self.engine.connect() as connection:
                res = connection.execute(text(query), params)
                result = [dict(row._mapping) for row in res.fetchall()][0]
            return result
        except Exception as e:
            print("Unable to execute the Select query")
            print(e)
            return None

    def executeUpdateQuery(self, query, params=None):
        try:
            with self.engine.begin() as connection:
                result = connection.execute(text(query), params)
            return result.rowcount
        except Exception as e:
            print("Unable to execute the Update query")
            print(e)
            return None
    
    def executeInsertQuery(self, query, params=None):
        try:
            with self.engine.begin() as connection:
                result = connection.execute(text(query), params)
                result = result.fetchone()
            return result[0] if result is not None else None
        except Exception as e:
            print("Unable to execute the Insert query")
            print(e)
            return None

class QueryExecutor(DBConnection):
    def __init__(self, connection_string):
        super().__init__(connection_string)
 
    def getCode(self):
        try:
            query = f'''
                SELECT
                    TOP 1
                    ID,
                    FunctionID,
                        CASE
                            WHEN FunctionType = 9 THEN 'C#'
                            WHEN FunctionType = 14 THEN 'SQL Query'
                            WHEN FunctionType = 28 THEN 'HTML CSS JS'
                            ELSE 'Unknown'
                        END AS FunctionTypeName,
                        FunctionType,
                        DataReadFlag,
                        DataUpdateFlag,
                        OriginalValue,
                        Prompt,
                        UpdateTableJSON
                    FROM AT_Apriso_GENAI_Operation_Datset
                    WHERE DataReadFlag = '0'
                    AND Active = 1;
            '''
            result = self.executeSelectQuery(query)
            return result
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)
            return None

    def updateDataReadFlag(self, id):
        try:
            query = f'''
                UPDATE AT_Apriso_GENAI_Operation_Datset SET DataReadFlag='1' WHERE ID=:id
            '''
            params = {'id': id}
            self.executeUpdateQuery(query, params)
            return True
        except Exception as e:
            print("Unable to execute the Update query")
            print(e)
            return False

    def updateCode(self, table_name, column_name, code, id):
        try:
            is_data_update_flag = '1' if column_name == "DataUpdateFlag" else '0'
            query = f'''
                UPDATE {table_name}
                SET {column_name} = CASE WHEN :is_data_update_flag = '1' THEN '1' ELSE :code END,LastUpdateOn = (select getdate()), LastupdatedBy = 'CursorAgent' 
                WHERE ID = :id
            '''
            params = {'is_data_update_flag': is_data_update_flag, 'code': code, 'id': id}

            return self.executeUpdateQuery(query, params)
        except Exception as e:
            print("Unable to execute the Update query")
            print(e)
            return False

    def extractXMLfromScriptTable(self, function_id):
        try:
            query = 'SELECT script FROM SCRIPT WHERE ID = ( SELECT ScriptID From FUNCTION_ WHERE ID = :function_id)'
            params = {'function_id': function_id}
            result = self.executeSelectQuery(query, params)
            return result.get('script')
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)
            return None

    def createRecordInCustomTable(self, code):
        try:
            query = '''
                INSERT INTO AT_Apriso_GENAI_Operation_Datset
                (OriginalValue ,UpdatedValue,DataReadFlag,CreatedOn, CreatedBy, Active)
                OUTPUT INSERTED.ID
                VALUES (:code, NULL, '1',(SELECT getutcdate()), 'CursorAgent', 1)
            '''
            params = {'code': code}
            return self.executeInsertQuery(query, params)
        except Exception as e:
            print("Unable to execute the Insert query")
            print(e)
            return None

    def updateXMLToScriptTable(self, xml_code, function_id):
        try:
            query = f'''
                UPDATE SCRIPT SET 
                    script = :xml_code ,
                    LastUpdateOn = (SELECT getutcdate()),
                    LastupdatedBy = 'CursorAgent'
                WHERE ID = (
                    SELECT ScriptID
                    FROM FUNCTION_
                    WHERE ID = :function_id
                )
            '''
            params = {'xml_code': xml_code, 'function_id': function_id}
            return self.executeUpdateQuery(query, params)
        except Exception as e:
            print("Unable to execute the Update query")
            print(e)
            return False

    def updateXMLToCustomTable(self, xml_code, custom_table_id):

        try:
            query = f'''
                UPDATE AT_Apriso_GENAI_Operation_Datset SET 
                    UpdatedValue = :xml_code ,
                    DataUpdateFlag = '1',
                    LastupdatedBy = 'CursorAgent',
                    LastUpdateOn = (SELECT getutcdate())
                WHERE ID = :custom_table_id
            '''
            params = {'xml_code': xml_code, 'custom_table_id': custom_table_id}
            return self.executeUpdateQuery(query, params)
        except Exception as e:
            print("Unable to execute the Update query")
            print(e)
            return False