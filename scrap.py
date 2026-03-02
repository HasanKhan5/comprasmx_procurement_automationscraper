from selenium.webdriver.common.by import By
from datetime import datetime
from insert_on_database import*
import os, sys, time, re, wx
import string
import insert_on_database
import Global_var

app = wx.App()

def remove_html(text):
    return re.sub(' +', ' ', re.sub(r'<.*?>', '', str(text)))

def scrap(links, driver):
    scrap_error = True
    while scrap_error:
        try:
            for i in links:
                driver.get(i['url'])
                driver.refresh()

                while True:
                    spinner = driver.find_element(By.CSS_SELECTOR, ".spinner")
                    if "none" in spinner.get_attribute("style"):
                        time.sleep(2)
                        break
                    time.sleep(2)

                segField = [''] * 50
               
                html_doc = ""   
                htmlpage = driver.find_element(By.XPATH,'//*[@class="card"]').get_attribute('outerHTML')
                html_doc = re.sub(r"\s+"," ",htmlpage)
                time.sleep(1) 
        
                while "<button" in html_doc:
                    remove = html_doc.partition('<button')[2].partition('</button>')[0]
                    html_doc = html_doc.replace('<button'+ remove +'</button>','')
                        
                while "<img" in html_doc:
                    remove_img = html_doc.partition('<img')[2].partition('>')[0]
                    html_doc = html_doc.replace('<img'+ remove_img +'>','')
                    
                segField = [''] * 50

                # **************************** Email ******************************
                segField[1] = remove_html(html_doc.partition('Correo electrónico unidad compradora:</label>')[2].partition("</span>")[0]).strip()

                # ****************************** purchaser_address ****************************      
                purchasing_unit = remove_html(html_doc.partition('Unidad compradora:</label>')[2].partition("</span>")[0]).strip()
                Bouquet = remove_html(html_doc.partition('Ramo:</label>')[2].partition("</span>")[0]).strip()
                Contact_name = remove_html(html_doc.partition('Responsable de la captura:</label>')[2].partition("</span>")[0]).strip()

                parts = []
                if Contact_name:
                    parts.append(f"Responsable de la captura: {Contact_name}")
                if Bouquet:
                    parts.append(f"Ramo: {Bouquet}")
                if purchasing_unit:
                    parts.append(f"Unidad compradora: {purchasing_unit}")
                segField[2] = "<br>\n".join(parts) if parts else ""

                # **************************** Purchaser_Country **************************
                segField[7] = Global_var.country_code

                # **************************** purch_url **************************
                segField[8] = "https://comprasmx.buengobierno.gob.mx"

                # ****************** Purchaser_name *****************
                purchaser = remove_html(html_doc.partition('Dependencia o Entidad:</label>')[2].partition("</span>")[0]).strip()
                segField[12] = purchaser.partition('-')[2].strip()
                
                # ******************** reference_no ******************
                segField[13] = remove_html(html_doc.partition('Número de procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()

                # **************************** notice_type ******************************
                segField[14] = '2' #news check

                # ************************** exe_number ************************
                segField[17] = Global_var.exe_no

                # **************************** short_descp ************************
                Title = remove_html(html_doc.partition('Nombre del procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()
                segField[19] = Title
                if segField[19] == segField[13]:
                    Title = remove_html(html_doc.partition('Descripción detallada del procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()
                    segField[19] = Title

                ReplyStrings = re.sub(r"[^A-Za-z0-9, ]", "", segField[19]).strip()
                alphaCount = sum(c.isalpha() for c in ReplyStrings)
                numCount = sum(c.isdigit() for c in ReplyStrings)
                if numCount > alphaCount:
                    Title = remove_html(html_doc.partition('Descripción detallada del procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()
                    segField[19] = Title

                reference = remove_html(html_doc.partition('Referencia / Número de control interno:</label>')[2].partition("</span>")[0]).strip()
                if reference == segField[19]:
                    segField[19] = remove_html(html_doc.partition('Descripción detallada del procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()

                if len(segField[19]) < 30:
                    segField[19] = remove_html(html_doc.partition('Descripción detallada del procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()   

                # **************************** deadline ******************************
                Deadline = remove_html(html_doc.partition('Fecha y hora de presentación y apertura de proposiciones:</label>')[2].partition("</label>")[0]).strip()
                Deadline = Deadline.partition(' ')[0].strip()
                if Deadline != '':
                    try:
                        datetime_object = datetime.strptime(Deadline, '%d/%m/%Y')
                        Deadline = datetime_object.strftime("%Y-%m-%d")
                        segField[24] = Deadline
                    except:pass

                # **************************** discription ******************************* 
                discription = remove_html(html_doc.partition('Descripción detallada del procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()
                segField[18] = string.capwords(str(discription))

                # ************************** Docpath *********************   
                segField[28] = str(driver.current_url)

                # ************************** source ********************************
                segField[31] = Global_var.source_name

                #*********************** Other Details ******************************
                rige_la_contratación = remove_html(html_doc.partition('Ley que rige la contratación:</label>')[2].partition("</label>")[0]).strip()
                Tipo_de_procedimiento = remove_html(html_doc.partition('Tipo de procedimiento de contratación:</label>')[2].partition("</span>")[0]).strip()
                Ncb_icb = remove_html(html_doc.partition('Carácter:</label>')[2].partition("</label>")[0]).strip()
                Tipo_de_contratación = remove_html(html_doc.partition('Tipo de contratación:</label>')[2].partition("</label>")[0]).strip()

                if Ncb_icb:
                    if Ncb_icb.strip().upper() == 'NACIONAL':
                        Global_var.ncb_icb = 'ncb'
                    else:
                        Global_var.ncb_icb = 'icb'
                else:
                    print('ncb_icb_text empty')

                parts = []
                if rige_la_contratación:
                    parts.append(f"Ley que rige la contratación: {rige_la_contratación}")
                if Tipo_de_procedimiento:
                    parts.append(f"Tipo de procedimiento de contratación: {Tipo_de_procedimiento}")
                if Ncb_icb:
                    parts.append(f"Carácter: {Ncb_icb}")
                if Tipo_de_contratación:
                    parts.append(f"Tipo de contratación: {Tipo_de_contratación}")

                segField[46] = "<br>\n".join(parts) if parts else ""

                new = segField[46].encode('ascii', 'ignore')  
                segField[46] = new.decode("utf-8")

                segField[27] = "0"
                segField[22] = "0"
                segField[26] = "0.0"
                segField[16] = '1'
                segField[17] = '0'
                segField[42] = segField[7]

                check_date(segField, html_doc)
                Global_var.Total += 1 
                print(" Total: " + str(Global_var.Total) + " Duplicate: " + str(Global_var.duplicate) + " Expired: " + str(Global_var.expired) + " Inserted: " + str(Global_var.inserted) + " Deadline Not given: " + str(Global_var.deadline_Not_given) + " QC Tenders: " + str(Global_var.QC_Tender),"\n")                          
            scrap_error = False
        except Exception as e:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            print("Error ON : ", sys._getframe().f_code.co_name + "--> " + str(e), "\n", exc_type, "\n", fname, "\n",exc_tb.tb_lineno)
            scrap_error = True        

def check_date(segField, html_doc):     
        deadline = (segField[24])
        curdate = datetime.now()
        curdate_str = curdate.strftime("%Y-%m-%d")
        try:
            if deadline != '':
                datetime_object_deadline = datetime.strptime(deadline, '%Y-%m-%d')
                datetime_object_curdate = datetime.strptime(curdate_str, '%Y-%m-%d')
                timedelta_obj = datetime_object_deadline - datetime_object_curdate
                day = timedelta_obj.days
                is_new = False
                if day > 0:
                    is_new = check_Duplication(segField)
                    if is_new :
                        Fileid,Filename = create_html_file(segField, html_doc)

                        insert_in_local(segField, Fileid)
                    else:
                        print('Duplicate Tender')
                        Global_var.duplicate += 1    
                else:
                    print("Expired Tender")
                    Global_var.expired += 1
            else:
                print("Deadline Not Given")
                Global_var.QC_Tender += 1
        except Exception as e:
            print(e)