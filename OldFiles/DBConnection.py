from sqlalchemy import create_engine, text
 
class SQLConnection:
    def __init__(self, connection_string):
        self.engine = create_engine(connection_string)
    
    def executeSelectQuery(self, query):
        try:
            with self.engine.connect() as connection:
                res = connection.execute(text(query))
                result = [dict(row._mapping) for row in res.fetchone()]
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)
            result = None
        finally:
            return result

class QueryExecutor:
    def __init__(self, connection_string):
        self.engine = create_engine(connection_string)
 
    def getCode(self):
        try:
            with self.engine.connect() as connection:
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

                result = connection.execute(text(query)).fetchall()[0]._mapping

            id = result.get('ID')
            with self.engine.begin() as connection:
                query = f'''
                    UPDATE AT_Apriso_GENAI_Operation_Datset SET DataReadFlag='1' WHERE ID=:id
                '''
                connection.execute(text(query), {'id': id})
 
            return result
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)
 
    def updateCode(self, table_name, column_name, code, id):
        try:
            # When column is DataUpdateFlag, set to 1; otherwise set to the code value
            is_data_update_flag = '1' if column_name == "DataUpdateFlag" else '0'
            query = text(f'''
                UPDATE {table_name}
                SET {column_name} = CASE WHEN :is_data_update_flag = '1' THEN '1' ELSE :code END,LastUpdateOn = (select getdate()), LastupdatedBy = 'CursorAgent' 
                WHERE ID = :id
            ''')
            params = {"is_data_update_flag": is_data_update_flag, "code": code, "id": id}
           
            # Print query with CASE and variables replaced (before executing)
            case_value = "1" if is_data_update_flag else (repr(code) if len(code) <= 300 else repr(code[:300]) + "...")
            display_sql = (
                f"UPDATE {table_name} SET {column_name} = CASE WHEN {is_data_update_flag} = '1' THEN '1' ELSE :code END, LastUpdateOn = (select getdate()), LastupdatedBy = 'CursorAgent' WHERE ID = {id}\n"
                f"  -> Resolved value: {case_value}"
            )
            print("Query (with values):", display_sql)
           
            with self.engine.begin() as connection:
                result = connection.execute(query, params)
                rowcount = result.rowcount
            if rowcount == 0:
                print("Warning: No rows updated (ID may not exist or no change).")
                return False
            print(f"Success: {rowcount} row(s) updated.")
            return True
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)
            return False

    def extractXMLfromScriptTable(self, function_id):
        try:
            query = f'SELECT script FROM SCRIPT WHERE ID = ( SELECT ScriptID From FUNCTION_ WHERE ID = :function_id)'
            with self.engine.connect() as connection:
                res = connection.execute(text(query), {'function_id': function_id})
                result = [dict(row._mapping) for row in res.fetchall()][0].get('script')
            return result
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)

    def createRecordInCustomTable(self, code):
        try:
            query = '''
                INSERT INTO AT_Apriso_GENAI_Operation_Datset
                (OriginalValue ,UpdatedValue,DataReadFlag,CreatedOn, CreatedBy, Active)
                OUTPUT INSERTED.ID
                VALUES (:code, NULL, '1',(SELECT getutcdate()), 'CursorAgent', 1)
            '''
            with self.engine.begin() as connection:
                result = connection.execute(text(query), {'code': code})
                row = result.fetchone()
            if row is None:
                return None
            return row[0]
        except Exception as e:
            print("Unable to execute the SQL query")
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
            with self.engine.begin() as connection:
                connection.execute(text(query), {'xml_code': xml_code, 'function_id': function_id})
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)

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
            with self.engine.begin() as connection:
                connection.execute(text(query), {'xml_code': xml_code, 'custom_table_id': custom_table_id})
        except Exception as e:
            print("Unable to execute the SQL query")
            print(e)
        