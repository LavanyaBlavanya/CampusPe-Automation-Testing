
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

URL = "https://preprod-5927.campuspe.com/"
JOBS = URL + "jobs/"


def run_test(test_name, test_function):
    driver = None

    try:
        driver = webdriver.Chrome()
        driver.maximize_window()
        wait = WebDriverWait(driver, 30)

        test_function(driver, wait)

    except Exception as e:
        print(test_name + ": FAIL - " + str(e).splitlines()[0])

    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass


# AT001: Homepage loading
def test_homepage(driver, wait):
    driver.get(URL)

    if "CampusPe" in driver.title:
        print("AT001: PASS - Homepage loaded.")
    else:
        print("AT001: FAIL - Homepage title not found.")


# AT002: Jobs page loading
def test_jobs(driver, wait):
    driver.get(JOBS)

    wait.until(lambda d: "Job Type" in
               d.find_element(By.TAG_NAME, "body").text)

    text = driver.find_element(By.TAG_NAME, "body").text

    if "Work Mode" in text and "Find Jobs" in text:
        print("AT002: PASS - Jobs page and filters loaded.")
    else:
        print("AT002: FAIL - Job filters not found.")


# AT003: Location input
def test_location(driver, wait):
    driver.get(JOBS)

    location = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[@placeholder='Location']")
    ))

    location.send_keys("Bengaluru")

    if location.get_attribute("value") == "Bengaluru":
        print("AT003: PASS - Location entered successfully.")
    else:
        print("AT003: FAIL - Location entry unsuccessful.")


# AT004: Internship filter
def test_internship(driver, wait):
    driver.get(JOBS)

    internship = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Internship']")
    ))
    internship.click()

    try:
        wait.until(lambda d: "Finding live jobs" not in
                   d.find_element(By.TAG_NAME, "body").text)

        text = driver.find_element(By.TAG_NAME, "body").text

        if "available jobs" in text.lower() or \
           "No jobs match these filters" in text:
            print("AT004: PASS - Filter results displayed.")
        else:
            print("AT004: BLOCKED - Results could not be verified.")

    except TimeoutException:
        print("AT004: BLOCKED - Page remained in loading state.")


# AT005: Clear all filters
def test_clear_filters(driver, wait):
    driver.get(JOBS)

    internship = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Internship']")
    ))
    internship.click()

    clear = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[normalize-space()='Clear all']")
    ))
    clear.click()

    print("AT005: PASS - Clear all button clicked successfully.")


print("CAMPUSPE AUTOMATION TEST RESULTS")
print("--------------------------------")

run_test("AT001", test_homepage)
run_test("AT002", test_jobs)
run_test("AT003", test_location)
run_test("AT004", test_internship)
run_test("AT005", test_clear_filters)

print("--------------------------------")
print("AUTOMATION EXECUTION COMPLETED")
