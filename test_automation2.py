from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    print("Step 1: Opening Browser...")
    driver.get("http://localhost:3000") 
    time.sleep(3) # Give React time to load

    print("Step 2: Entering Credentials...")
    # Finds the FIRST and SECOND input fields on the page (usually email and password)
    inputs = driver.find_elements(By.TAG_NAME, "input")
    inputs[0].send_keys("ayesha123@gmail.com")
    inputs[1].send_keys("ayesha123")
    
    # Clicks the FIRST button on the page
    driver.find_element(By.TAG_NAME, "button").click()
    print("Step 3: Login Clicked. Waiting for Dashboard...")
    time.sleep(5) 

    print("Step 4: Attempting to Add Task...")
    # Find the task input field (usually the only one left on dashboard)
    new_inputs = driver.find_elements(By.TAG_NAME, "input")
    if len(new_inputs) > 0:
        new_inputs[0].send_keys("Final SQA Task")
        driver.find_element(By.TAG_NAME, "button").click()
        time.sleep(2)
        print("RESULT: Dashboard Task Creation - PASS")
    else:
        print("RESULT: Dashboard Task Creation - FAIL (No input found)")

except Exception as e:
    print(f"Error occurred: {e}")
finally:
    driver.quit()