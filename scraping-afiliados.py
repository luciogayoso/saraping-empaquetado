import sys
import os
import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium_stealth import stealth

def iniciar_driver():
    options = Options()
    # Modo headless (opcional, quítalo si quieres ver qué hace el bot)
    # options.add_argument("--headless") 
    
    # Configuraciones para pasar desapercibido
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.add_argument("--start-maximized")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # User-Agent actualizado
    ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    options.add_argument(f'user-agent={ua}')

    # Instalación automática del driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    # Aplicar Stealth
    stealth(driver,
            languages=["es-ES", "es"],
            vendor="Google Inc.",
            platform="Win32",
            webgl_vendor="Intel Inc.",
            renderer="Intel Iris OpenGL Engine",
            fix_hairline=True,
            )
    return driver

def scrape_amazon(url_producto):
    driver = iniciar_driver()
    try:
        print(f"[*] Accediendo a: {url_producto}")
        driver.get(url_producto)
        
        # Pausa aleatoria para simular lectura humana
        time.sleep(random.uniform(3, 6))

        # Ejemplo: Extraer título del producto
        # Usamos esperas explícitas en lugar de time.sleep fijo
        wait = WebDriverWait(driver, 10)
        titulo = wait.until(EC.presence_of_element_located((By.ID, "productTitle"))).text.strip()
        
        try:
            # El precio es dinámico, intentamos varias opciones
            precio = driver.find_element(By.CLASS_NAME, "a-price-whole").text
            centavos = driver.find_element(By.CLASS_NAME, "a-price-fraction").text
            precio_total = f"{precio},{centavos}€"
        except:
            precio_total = "No encontrado"

        print(f"\n[ÉXITO]")
        print(f"Producto: {titulo}")
        print(f"Precio: {precio_total}")

    except Exception as e:
        print(f"\n[ERROR] Ocurrió un fallo: {e}")
    
    finally:
        print("\n[*] Cerrando en 5 segundos...")
        time.sleep(5)
        driver.quit()

if __name__ == "__main__":
    # URL de prueba (puedes pedirla por input si quieres)
    url = input("Pega la URL de Amazon: ")
    scrape_amazon(url)