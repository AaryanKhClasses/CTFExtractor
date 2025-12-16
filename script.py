import os
import re
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configuration
CTF_URL = "https://demo.ctfd.io/"
CTF_NAME = "demo_ctf"
USERNAME = "admin"
PASSWORD = "password"
TEMPLATE = "./template.md"

if not os.path.exists(CTF_NAME):
    os.makedirs(CTF_NAME)

driver = webdriver.Chrome()
driver.get(CTF_URL + "/challenges")

# Login Page
input_name = driver.find_element(By.ID, value="name")
input_password = driver.find_element(By.ID, value="password")
submit_button = driver.find_element(By.ID, value="_submit")

input_name.send_keys(USERNAME)
input_password.send_keys(PASSWORD)
submit_button.click()

# Challenges Page
while True:
    buttons = WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "challenge-button")))
    for i in range(len(buttons)):
        buttons = WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.CLASS_NAME, "challenge-button")))
        button = buttons[i]
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(button))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.3)
        button.click()

        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "challenge")))
        name = re.sub(r"[/\\:*?'\"<>|]", "-", driver.find_element(By.CLASS_NAME, "challenge-name").text)
        value = driver.find_element(By.CLASS_NAME, "challenge-value").text
        desc = driver.find_element(By.CLASS_NAME, "challenge-desc").text
        attachments = []
        if(driver.find_elements(By.CLASS_NAME, "challenge-files")):
            attachments = driver.find_element(By.CLASS_NAME, "challenge-files").find_elements(By.TAG_NAME, "a")

        with open(TEMPLATE, "r") as f:
            template = f.read()
        content = template.replace("{{ctf_name}}", CTF_NAME)
        content = content.replace("{{name}}", name)
        content = content.replace("{{value}}", value)
        content = content.replace("{{desc}}", desc)
        os.makedirs(f"./{CTF_NAME}/{name}", exist_ok=True)
        filename = f"./{CTF_NAME}/{name}/README.md"
        with open(filename, "w") as f:
            f.write(content)

        for j, attachment in enumerate(attachments):
            file_url = attachment.get_attribute("href")
            file_name = attachment.text
            cookies = {cookie['name']: cookie['value'] for cookie in driver.get_cookies()}
            response = requests.get(file_url, cookies=cookies)
            with open(f"./{CTF_NAME}/{name}/{file_name}", "wb") as f:
                f.write(response.content)

        driver.get(CTF_URL + "/challenges")
        WebDriverWait(driver, 10).until(EC.invisibility_of_element_located((By.ID, "challenge-window")))
        WebDriverWait(driver, 10).until(EC.invisibility_of_element_located((By.CLASS_NAME, "modal-backdrop")))
    break

driver.quit()
print("All challenges have been processed.")
