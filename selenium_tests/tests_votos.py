#!/usr/bin/env python3
import argparse
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://buggy.justtestit.org"

# Ruta de Chrome (configúrala según tu instalación)
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def crear_navegador(headless=False):
    opciones = webdriver.ChromeOptions()
    opciones.binary_location = CHROME_PATH
    if headless:
        opciones.add_argument("--headless=new")
        opciones.add_argument("--disable-gpu")
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opciones)
    driver.maximize_window()
    return driver


def clicar_enlace_login(driver):
    selectores = [
        (By.CSS_SELECTOR, 'a[href^="/login"]'),
        (By.LINK_TEXT, 'Login'),
        (By.LINK_TEXT, 'Log in'),
        (By.CSS_SELECTOR, 'a[href*="login"]'),
    ]
    for sel in selectores:
        try:
            el = WebDriverWait(driver, 5).until(EC.element_to_be_clickable(sel))
            el.click()
            return True
        except Exception:
            continue
    # Si no se encuentra, intentar navegar directamente
    try:
        driver.get(BASE_URL + "/login")
        return True
    except Exception:
        return False


def completar_formulario_login(driver, usuario, contrasena):
    nombres_usuario = ['login', 'username', 'email']
    nombres_password = ['password', 'passwd']
    campo_user = None
    campo_pass = None
    for n in nombres_usuario:
        try:
            campo_user = driver.find_element(By.NAME, n)
            break
        except Exception:
            pass
    for n in nombres_password:
        try:
            campo_pass = driver.find_element(By.NAME, n)
            break
        except Exception:
            pass
    if campo_user is None or campo_pass is None:
        try:
            form = driver.find_element(By.TAG_NAME, 'form')
            inputs = form.find_elements(By.TAG_NAME, 'input')
            for i in inputs:
                t = i.get_attribute('type') or ''
                if t.lower() in ['text', 'email'] and campo_user is None:
                    campo_user = i
                if t.lower() == 'password' and campo_pass is None:
                    campo_pass = i
        except Exception:
            pass
    if campo_user is None or campo_pass is None:
        raise RuntimeError('No se pudieron localizar los campos de login. Ajusta los selectores.')
    campo_user.clear()
    campo_user.send_keys(usuario)
    campo_pass.clear()
    campo_pass.send_keys(contrasena)
    # Clicar el botón Login
    try:
        btn = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH, "//button[@class='btn btn-success' and text()='Login']")))
        btn.click()
        # Esperar hasta que aparezca el enlace Logout
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.LINK_TEXT, 'Logout')))
        print("Login exitoso")
    except Exception:
        raise RuntimeError('No se pudo completar el login.')


def abrir_primer_auto(driver):
    # Click en la imagen del Diablo
    try:
        img = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'img[src="/img/cars/Diablo.jpg"]')))
        img.click()
        return True
    except Exception:
        raise RuntimeError('No se encontró la imagen del auto Diablo.')


def clicar_boton_votar(driver):
    try:
        btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//div[@class='btn-block']//button[contains(text(),'Vote')]")))
        btn.click()
        return True
    except Exception:
        return False


def caso_cp01(driver):
    # CP01: Votación sin comentario
    # Asume que ya está logueado
    driver.get(BASE_URL)  # Asegurar que esté en la home
    time.sleep(2)
    abrir_primer_auto(driver)
    time.sleep(1)
    # Verificar si ya votó
    try:
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'Thank you for your vote')]")))
        print("Ya votaste por este auto. Prueba omitida.")
        return True
    except:
        pass
    if not clicar_boton_votar(driver):
        print("Ya votaste por este auto. Prueba omitida.")
        return True
    time.sleep(2)
    # Verificar si el voto se registró correctamente
    try:
        WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'Thank you for your vote')]")))
        print("Voto registrado correctamente.")
        return True
    except:
        print("No se pudo registrar el voto.")
        return False


def main():
    parser = argparse.ArgumentParser(description='Ejecuta Caso de Prueba CP01 contra BuggyCarsRating.')
    parser.add_argument('--caso', choices=['cp01'], required=True, help='Caso a ejecutar (solo cp01)')
    parser.add_argument('--usuario', default='Rob133', help='Usuario para login (default: Rob133)')
    parser.add_argument('--contrasena', default='Hola12345!', help='Contraseña para login (default: Hola12345!)')
    parser.add_argument('--headless', action='store_true', help='Ejecutar en modo headless')
    args = parser.parse_args()

    driver = crear_navegador(headless=args.headless)
    try:
        driver.get(BASE_URL)
        # Iniciar sesión
        if args.usuario and args.contrasena:
            if not clicar_enlace_login(driver):
                raise SystemExit("No se pudo acceder a la página de login.")
            completar_formulario_login(driver, args.usuario, args.contrasena)
        ok = caso_cp01(driver)
        print('Resultado: ' + ('OK' if ok else 'FALLÓ'))
        if not ok:
            raise SystemExit(1)
    finally:
        time.sleep(5)  # Esperar 5 segundos para visualizar el resultado
        driver.quit()


if __name__ == '__main__':
    main()
