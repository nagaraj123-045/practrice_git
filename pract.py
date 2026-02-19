from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Step 1: Launch Chrome browser
driver = webdriver.Chrome()

# Step 2: Open W3Schools website
driver.get("https://www.w3schools.com/html/")

# Step 3: Maximize browser window
driver.maximize_window()

# Step 4: Wait for page to load
time.sleep(2)

# Step 5: Verify page title
if "HTML Tutorial" in driver.title:
    print("Title Test Passed")
else:
    print("Title Test Failed")

# Step 6: Click 'Try it Yourself' button
driver.find_element(By.LINK_TEXT, "Try it Yourself »").click()

# Step 7: Wait for new tab
time.sleep(3)

# Step 8: Switch to new tab
driver.switch_to.window(driver.window_handles[1])

# Step 9: Verify new page opened
if "Tryit Editor" in driver.title:
    print("Try It Yourself Page Opened Successfully")
else:
    print("Try It Yourself Page Failed")

# Step 10: Close browser
driver.quit()
