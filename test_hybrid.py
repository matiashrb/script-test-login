import pytest
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#datos de prueba
URL = "https://www.saucedemo.com/"
USER = "standard_user"
PASS = "secret_sauce"

def test_login_hibrido():
    print (f"Conectando al servidor:{URL}")
    response = requests.get(URL) #Respuesta

    #Verificamos
    assert response.status_code == 200, "EL SERVIDOR ESTA CAIDO"
    print("Servidor corriendo, prueba pasada")

    #LOGIN
    driver = webdriver.Chrome()
    driver.implicitly_wait(5)

    try:
        driver.get(URL) #entramos a la URL

        #elementos
        driver.find_element(By.ID, "user-name").send_keys(USER)
        driver.find_element(By.ID, "password").send_keys(PASS)
        driver.find_element(By.ID, "login-button").click()

        #validacion logeo
        url_actual = driver.current_url
        assert "inventory" in url_actual, "LOGIN FALLIDO, NO SUPERO LA PRUEBA"
        print("LOGIN APROBADO")
    finally:
        driver.quit()
