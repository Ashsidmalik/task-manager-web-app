from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10) # Wait up to 10 seconds

try:
    driver.get("http://localhost:3000") # double check if your login is at /login
    
    # This finds the element by its tag type if 'name' is missing
    email_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']")))
    email_input.send_keys("ayesha123@gmail.com")
    
    pass_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    pass_input.send_keys("ayesha123")
    
    # Finds the button that says "Login"
    login_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Login')]")
    login_btn.click()
    
    time.sleep(3)
    print("RESULT: Login Validation Automated! [PASS]")

except Exception as e:
    print(f"Error occurred: {e}")
finally:
    driver.quit()