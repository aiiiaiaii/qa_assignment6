import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

USER_NAME = "issatayevaaldina_0jp4jt" 
ACCESS_KEY = "PoZ3bXzthxWa6xmAqosV"

def run_test(browser_name, os_name, os_version):
    # BrowserStack (Task 2)
    if browser_name == "Chrome":
        options = ChromeOptions()
    else:
        options = FirefoxOptions()

    bstack_options = {
        "os": os_name,
        "osVersion": os_version,
        "browserName": browser_name,
        "userName": USER_NAME,
        "accessKey": ACCESS_KEY,
        "sessionName": f"Test on {browser_name}"
    }
    options.set_capability('bstack:options', bstack_options)
    
    driver = webdriver.Remote(
        command_executor=f"https://hub-cloud.browserstack.com/wd/hub",
        options=options
    )
    driver.implicitly_wait(10)

    try:
        # Excel (Task 1)
        workbook = openpyxl.load_workbook('flight_data.xlsx')
        sheet = workbook.active

        print(f"\n>>> Запуск в браузере: {browser_name}")

        for row in sheet.iter_rows(min_row=2, values_only=True):
            dep, dest, expected = row
            
            driver.get("https://blazedemo.com")
            
            # Interaction with the form
            Select(driver.find_element(By.NAME, "fromPort")).select_by_value(dep)
            Select(driver.find_element(By.NAME, "toPort")).select_by_value(dest)
            driver.find_element(By.CSS_SELECTOR, "input.btn-primary").click()
            
            # Assertion 
            actual_text = driver.find_element(By.TAG_NAME, "h3").text
            
            if expected in actual_text:
                print(f"[PASSED] {dep} -> {dest}")
            else:
                print(f"[FAILED] {dep} -> {dest}. Ожидали: {expected}, Получили: {actual_text}")

    finally:
        driver.quit()

if __name__ == "__main__":
    run_test("Chrome", "Windows", "11")
    run_test("Firefox", "Windows", "10")