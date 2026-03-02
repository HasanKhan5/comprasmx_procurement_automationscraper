from datetime import datetime
import time
import Global_var
import database
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def check_Duplication(segfield):
    while True:
        try:
            print("Code On check_Duplication")
            connection = database.DB_Connection()
            mycursor = connection.cursor()
            thread_id = connection.thread_id()
            if segfield[13] != '' and segfield[24] != '' and segfield[7] != '':
                commandText = "SELECT Posting_Id FROM " + Global_var.local_table_name + " WHERE tender_notice_no = %s AND country = %s AND doc_last = %s LIMIT 1"
                params = (segfield[13], segfield[7], segfield[24])
            elif segfield[13] != "" and segfield[7] != "":
                commandText = "SELECT Posting_Id FROM " + Global_var.local_table_name + " WHERE tender_notice_no = %s AND country = %s LIMIT 1"
                params = (segfield[13], segfield[7])
            elif segfield[19] != "" and segfield[24] != "" and segfield[7] != "":
                commandText = "SELECT Posting_Id FROM " + Global_var.local_table_name + " WHERE short_desc = %s AND doc_last = %s AND country = %s LIMIT 1"
                params = (segfield[19], segfield[24], segfield[7])
            else:
                commandText = "SELECT Posting_Id FROM " + Global_var.local_table_name + " WHERE short_desc = %s AND country = %s LIMIT 1"
                params = (segfield[19], segfield[7])
            mycursor.execute(commandText, params)
            results = mycursor.fetchall()
            mycursor.close()
            connection.close()
            print("Code Reached On check_Duplication")
            if len(results) > 0:
                return False
            else:
                return True
        except Exception as e:
            database.kill_query(thread_id)
            print(e)

def create_html_file(segField, html_doc):
    while True:
        try:
            print("create_html_file...")
            exe_number = str(Global_var.exe_no) 
            Current_dateTime = datetime.now().strftime("%Y%m%d%H%M%S%f")
            Fileid = "".join([exe_number, Current_dateTime])
            Final_Doc = """
            <html>
            <head>
                <meta content="text/html; charset=utf-8" http-equiv="Content-Type" />
                <title>Tender Document</title>
                <style>
                    body {{
                        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                        background-color: #f5f5f5;
                        padding: 20px;
                    }}
                    .container {{
                        background-color: #ffffff;
                        border: 1px solid #ddd;
                        border-radius: 8px;
                        padding: 20px;
                        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
                    }}
                    .source-link {{
                        margin-top: 20px;
                        padding-top: 15px;
                        border-top: 1px solid #eee;
                        font-size: 16px;
                    }}
                    .source-link a {{
                        color: #007BFF;
                        text-decoration: none;
                        font-weight: bold;
                    }}
                    .source-link a:hover {{
                        text-decoration: underline;
                    }}
                </style>
            </head>
            <body>
                <div class="container">
                    {html_doc}
                    <div class="source-link">
                        <span>Click Here For Main Source Page:</span><br/>
                        <a href="{url}" target="_blank">Click Here</a>
                    </div>
                </div>
            </body>
            </html>
            """.format(html_doc=html_doc, url=segField[28])
            if Global_var.file_upload == '1':
                filename = upload_to_Zdrive(segField,Fileid,Final_Doc)
            return Fileid,filename
        except Exception as e:
            print(e)

def upload_to_Zdrive(segField,Fileid,Final_Doc):
    while True:
        try:
            filename =  Fileid + ".html"
            # filepath = "D:\\test\\" + filename
            filepath = "Z:\\" + filename
            file1 = open(filepath , "w" , encoding='utf-8')
            file1.write(Final_Doc)
            file1.close()
            return filename
        except Exception as e:
            print(e,str(filename))
    
def insert_in_local(segfield_local,Fileid):
    while True:
        connection = database.DB_Connection()
        mycursor = connection.cursor()
        thread_id = connection.thread_id()
        sql = "INSERT INTO " + Global_var.local_table_name + " (Tender_ID,Country,tender_notice_no,short_desc,doc_last,tender_doc_file,source)VALUES(%s,%s,%s,%s,%s,%s,%s)"
        val = (str(Fileid),str(segfield_local[7]),str(segfield_local[13]),str(segfield_local[19]),str(segfield_local[24]),str(segfield_local[28]),str(segfield_local[31]))
        try:
            mycursor.execute(sql, val)
            connection.commit()
            mycursor.close()
            connection.close()
            print("Code Reached On insert_in_Local")
            break
        except Exception as e:
            database.kill_query(thread_id)
            print(e,str(segfield_local[28]))