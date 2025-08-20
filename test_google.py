import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

TIMEOUT = 15

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless=new")  # si querés headless
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                              options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

def maybe_accept_consent(driver):
    wait = WebDriverWait(driver, 8)
    candidates = [
        (By.ID, "L2AGLb"),
        (By.XPATH, "//button[.//div[normalize-space()='Acepto']]"),
        (By.XPATH, "//button[normalize-space()='Acepto todo']"),
        (By.XPATH, "//button[normalize-space()='Estoy de acuerdo']"),
        (By.XPATH, "//button[normalize-space()='Agree to all']"),
    ]
    for how, what in candidates:
        try:
            btn = wait.until(EC.element_to_be_clickable((how, what)))
            btn.click()
            return
        except Exception:
            pass

def test_google_search(driver):
    # /ncr evita redirecciones; fijamos idioma/región
    driver.get("https://www.google.com/ncr?hl=es-419&gl=AR")
    maybe_accept_consent(driver)

    wait = WebDriverWait(driver, TIMEOUT)

    # A veces es <input>, otras <textarea>; usamos cualquiera de los dos
    box = wait.until(
        EC.visibility_of_any_elements_located((
            (By.CSS_SELECTOR, "textarea[name='q']"),
            (By.NAME, "q"),
        ))
    )[0]
    box.clear()
    box.send_keys("Selenium Python")
    box.send_keys(Keys.ENTER)

    # Esperamos resultados por varias vías alternativas
    wait.until(EC.any_of(
        EC.presence_of_element_located((By.ID, "search")),
        EC.presence_of_element_located((By.ID, "rso")),
        EC.presence_of_element_located((By.XPATH, "//h3"))
    ))

    # Validación: al menos 1 resultado que contenga "selenium" en el título
    results = driver.find_elements(By.XPATH, "//h3")
    assert any("selenium" in h.text.lower() for h in results), \
        f"No se encontraron resultados relevantes. h3 capturados: {[h.text for h in results][:5]}"
