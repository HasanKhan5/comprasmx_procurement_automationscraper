from seleniumwire import webdriver
from selenium.webdriver.common.by import By
import json, gzip, time
from scrap import*

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://comprasmx.buengobierno.gob.mx/sitiopublico/#/")
time.sleep(5)

links = []
while True:
    expedientes_requests = []

    for req in driver.requests:
        if req.response and "expedientes" in req.url:
            expedientes_requests.append(req)

    # driver.requests.clear()

    if not expedientes_requests:
        print("No expedientes requests found on this page.")
        break

    last_request = expedientes_requests[-1]
    print("Last expedientes request:", last_request.url)

    body = last_request.response.body
    if last_request.response.headers.get("Content-Encoding") == "gzip":
        body = gzip.decompress(body)

    try:
        data = json.loads(body.decode("utf-8"))
    except json.JSONDecodeError:
        print(f"Skipping non-JSON response: {last_request.url}")
        break

    tenders = data['data'][0].get('registros', [])
    if not tenders:
        print("No tenders found.")
        break

    for tender in tenders:
        uuid_procedimiento = tender.get("uuid_procedimiento")
        url = f"https://comprasmx.buengobierno.gob.mx/sitiopublico/#/sitiopublico/detalle/{uuid_procedimiento}/procedimiento"
        links.append({"url": url})
        print(url)

    next_page = driver.find_element(By.XPATH, '//*[@class="p-paginator p-component ng-star-inserted"]/button[3]')
    if "p-disabled" in next_page.get_attribute("outerHTML"):
        print("No more pages.")
        break

    driver.execute_script("arguments[0].scrollIntoView();", next_page)
    next_page.click()

    while True:
        spinner = driver.find_element(By.CSS_SELECTOR, ".spinner")
        if "none" in spinner.get_attribute("style"):
            time.sleep(1)
            break
        time.sleep(1)

print(f"\nTotal links collected: {len(links)}")
scrap(links, driver)