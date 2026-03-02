import pymysql.cursors
import sys, os
import time

def DB_Connection():
    connection = ''
    a = 0
    while a == 0:
        try:
            # connection = pymysql.connect(host = 'localhost', user = "root", passwd = "", db ="gts")
            
            return connection
        except Exception as e:
            exc_type , exc_obj , exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print("Error ON : " , sys._getframe().f_code.co_name + "--> " + str(e) , "\n" , exc_type , "\n" , fname ,"\n" , exc_tb.tb_lineno)
            a = 0
            time.sleep(10)      