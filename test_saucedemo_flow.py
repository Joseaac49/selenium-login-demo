import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class SauceDemoTests(unittest.TestCase):

    def setUp(self):
        print("\n🚀 Iniciando prueba completa en SauceDemo...")

        options = Options()
        options.add_argument("--incognito")
        self.driver = webdriver.Chrome(options=options)
        self.driver.get("https://www.saucedemo.com")
        self.driver.maximize_window()
        time.sleep(2)

    def test_login_and_purchase(self):
        driver = self.driver

        print("🔐 Logueando usuario válido...")
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(2)

        self.assertTrue(driver.find_element(By.CLASS_NAME, "inventory_list").is_displayed(), "❌ No se accedió al inventario")
        print("✅ Login exitoso.")

        print("🛒 Agregando producto al carrito...")
        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
        time.sleep(1)

        print("🛍️ Yendo al carrito...")
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        time.sleep(1)

        print("➡️ Iniciando checkout...")
        driver.find_element(By.ID, "checkout").click()
        time.sleep(1)

        print("✍️ Completando datos del comprador...")
        driver.find_element(By.ID, "first-name").send_keys("Jose")
        driver.find_element(By.ID, "last-name").send_keys("Aguilar")
        driver.find_element(By.ID, "postal-code").send_keys("1234")
        time.sleep(1)

        driver.find_element(By.ID, "continue").click()
        time.sleep(1)

        print("✅ Finalizando compra...")
        driver.find_element(By.ID, "finish").click()
        time.sleep(2)

        confirmation = driver.find_element(By.CLASS_NAME, "complete-header")
        self.assertIn("THANK YOU", confirmation.text.upper(), "❌ La compra no se completó correctamente")
        print("🎉 Compra completada con éxito.")

        print("↩️ Volviendo al inicio...")
        driver.find_element(By.ID, "back-to-products").click()
        time.sleep(1)

        print("🔚 Ejecutando logout...")
        driver.find_element(By.ID, "react-burger-menu-btn").click()
        time.sleep(1)
        driver.find_element(By.ID, "logout_sidebar_link").click()
        time.sleep(2)

        self.assertIn("saucedemo", driver.current_url)
        print("👋 Logout exitoso.")

    def test_login_failed(self):
        driver = self.driver

        print("🔐 Probando login inválido...")
        driver.find_element(By.ID, "user-name").send_keys("usuario_invalido")
        driver.find_element(By.ID, "password").send_keys("contraseña_falsa")
        driver.find_element(By.ID, "login-button").click()
        time.sleep(2)

        error_message = driver.find_element(By.CLASS_NAME, "error-message-container").text
        self.assertIn("Epic sadface", error_message, "❌ No se mostró mensaje de error esperado")
        print("❗ Login fallido correctamente detectado.")

    def tearDown(self):
        print("🧹 Cerrando navegador...\n")
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
