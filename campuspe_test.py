
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

driver.get("https://preprod-5927.campuspe.com/")

print("Page Title:", driver.title)
print("Current URL:", driver.current_url)

driver.quit()

