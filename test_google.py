from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Abre Chrome
driver = webdriver.Chrome()

# Va a Google
driver.get("https://www.saucedemo.com")

# Escribe algo en la búsqueda
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("QA Automation con Python")
search_box.send_keys(Keys.RETURN)

# Espera 10 segundos
time.sleep(10)

# Cierra el navegador
driver.quit()