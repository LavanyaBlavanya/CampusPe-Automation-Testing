

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 20)

try:
    driver.get("https://preprod-5927.campuspe.com/jobs/")

    internship = wait.until(lambda d: d.find_element(
        By.XPATH, "//button[normalize-space()='Internship']"
    ))
    internship.click()

    print("Internship selected.")

    clear = wait.until(lambda d: d.find_element(
        By.XPATH, "//button[normalize-space()='Clear all']"
    ))
    clear.click()

    print("Clear all clicked.")

    print("AT005: PASS - Filter clearing interaction completed.")

except Exception as e:
    print("AT005: ERROR")
    print(str(e).splitlines()[0])

finally:
    driver.quit()
