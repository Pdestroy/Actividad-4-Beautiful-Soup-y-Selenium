from webdriver_manager.chrome import ChromeDriverManager

from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait as Wait
from bs4 import BeautifulSoup
import time
import pandas as pd

USER = "standard_user"

PASSWORD = "secret_sauce"

def main():
    service=Service(ChromeDriverManager().install())
    option=webdriver.ChromeOptions()
    #option.add_argument("--headless")
    option.add_argument("--window-size=1920,1080")
    driver= Chrome(service=service, options=option)
    driver.get("https://www.saucedemo.com/")
    user_input = driver.find_element(By.ID, "user-name")
    user_input.send_keys(USER)
    pass_input = driver.find_element(By.ID, "password")
    pass_input.send_keys(PASSWORD)
    button = driver.find_element(By.ID, "login-button")
    button.click()

    html = driver.page_source
    soup = BeautifulSoup(html, "html.parser")
    productos = soup.find_all("div", class_="inventory_item")
    for producto in productos:
     nombre = producto.find("div", class_="inventory_item_name").text
     descripcion = producto.find("div", class_="inventory_item_desc").text
     precio = producto.find("div", class_="inventory_item_price").text
    
    nombres = []
    descripciones = []
    precios = []
    productos = soup.find_all("div", class_="inventory_item")
    for producto in productos:
     nombres.append(producto.find("div", class_="inventory_item_name").text)
     descripciones.append(producto.find("div", class_="inventory_item_desc").text)
     precios.append(producto.find("div", class_="inventory_item_price").text)
    df = pd.DataFrame({
        "nombre": nombres,
        "descripcion": descripciones,
        "precio": precios
    })
    print(df)

    time.sleep(10)
    driver.quit()

if __name__ =="__main__":
    main()