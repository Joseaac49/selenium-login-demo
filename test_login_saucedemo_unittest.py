import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class LoginTestSauceDemo(unittest.TestCase):

    def setUp(self):
        print("\n🚀 Iniciando test de login en SauceDemo...")

        options = Options()
        options.add_argument("--incognito")  # Abrir en modo incógnito
        self.driver = webdriver.Chrome(options=options)
        self.driver.get("https://www.saucedemo.com")
        self.driver.maximize_window()
        time.sleep(2)

    def test_login_successful(self):
        driver = self.driver

        print("🧾 Completando credenciales...")
        username = driver.find_element(By.ID, "user-name")
        username.send_keys("standard_user")
        time.sleep(1.5)

        password = driver.find_element(By.ID, "password")
        password.send_keys("secret_sauce")
        time.sleep(1.5)

        print("🔐 Haciendo clic en el botón de login...")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(3)

        print("🔎 Verificando acceso a la página de inventario...")
        inventory_container = driver.find_element(By.CLASS_NAME, "inventory_list")
        self.assertTrue(inventory_container.is_displayed(), "❌ No se mostró la página de inventario")
        print("✅ Login exitoso.")

    def tearDown(self):
        print("🧹 Cerrando navegador...\n")
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
